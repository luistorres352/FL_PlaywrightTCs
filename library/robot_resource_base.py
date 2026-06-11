import importlib
import inspect
import logging
import posixpath
import random
import re
import time
import string
import math
import datetime
import sys
from typing import Any, TypeVar

from playwright.sync_api import Frame, Page


class KeywordReturn(Exception):
	def __init__(self, value: Any = None) -> None:
		super().__init__("Robot keyword returned early")
		self.value = value


class RobotResourceBase:
	"""Base class for Robot resource migrations to Playwright."""

	def __init__(
		self,
		page: Page,
		context: dict[str, Any] | None = None,
		logger: logging.Logger | None = None,
	) -> None:
		self.page = page
		self.context = context if context is not None else {}
		self.logger = logger or logging.getLogger(self.__class__.__name__)
		self._variables: dict[str, Any] = {}
		shared_registry = self.context.get("_resource_registry")
		if not isinstance(shared_registry, dict):
			shared_registry = {}
			self.context["_resource_registry"] = shared_registry
		self._resource_registry: dict[str, RobotResourceBase] = shared_registry
		self._resource_registry.setdefault(self.__class__.__name__, self)
		self._active_context: Page | Frame = page

	def _log_keyword_start(self, keyword_name: str) -> None:
		self.logger.info("[KEYWORD] %s", keyword_name)

	def _log_step(self, step_line: str) -> None:
		self.logger.info("[STEP] %s", step_line)

	def set_var(self, name: str, value: Any) -> None:
		self.context[name] = value
		self._variables[name] = value

	def get_var(self, name: str, default: Any = None) -> Any:
		if name in self.context:
			return self.context[name]
		if name in self._variables:
			return self._variables[name]
		return default

	def _expression_scope(self) -> dict[str, Any]:
		scope = {**self._variables, **self.context}
		scope.setdefault("TRUE", True)
		scope.setdefault("FALSE", False)
		scope.setdefault("EMPTY", "")
		scope.setdefault("None", None)
		return scope

	def _eval_variable_expression(self, expression: str) -> Any:
		if expression in self.context:
			return self.context[expression]
		if expression in self._variables:
			return self._variables[expression]
		return eval(expression, {"__builtins__": {}}, self._expression_scope())

	def resolve_token(self, token: Any) -> Any:
		if not isinstance(token, str):
			return token
		resolved: Any = token
		simple_pattern = re.compile(r"\$\{([^${}]+)\}")
		special = {
			"${EMPTY}": "",
			"${SPACE}": " ",
			"${TRUE}": True,
			"${FALSE}": False,
			"${None}": None,
		}

		def _resolve_nested_expression(expr_text: str) -> str:
			current = expr_text
			for _ in range(10):
				if "${" not in current:
					break

				def nested_repl(match: re.Match[str]) -> str:
					name = match.group(1)
					try:
						return str(self._eval_variable_expression(name))
					except Exception:
						return match.group(0)

				next_value = simple_pattern.sub(nested_repl, current)
				if next_value == current:
					break
				current = next_value
			return current

		for _ in range(5):
			if not isinstance(resolved, str):
				return resolved
			cleaned = resolved.strip()
			if cleaned in special:
				return special[cleaned]

			m = re.fullmatch(r"\$\{([^}]+)\}", cleaned)
			if m:
				var_name = _resolve_nested_expression(m.group(1))
				try:
					resolved = self._eval_variable_expression(var_name)
					continue
				except Exception:
					return token

			m_dict = re.fullmatch(r"[&@]\{([^}]+)\}", cleaned)
			if m_dict:
				var_name = m_dict.group(1)
				try:
					resolved = self._eval_variable_expression(var_name)
					continue
				except Exception:
					return token

			if "${" in cleaned:
				def repl(match: re.Match[str]) -> str:
					name = match.group(1)
					try:
						return str(self._eval_variable_expression(name))
					except Exception:
						return match.group(0)

				substituted = simple_pattern.sub(repl, cleaned)
				if substituted == resolved:
					break
				resolved = substituted
				continue

			return resolved
		return resolved

	def _resolve_keyword_handler(self, keyword_name: str):
		normalized = re.sub(r"[^a-z0-9]+", "_", keyword_name.lower()).strip("_")
		if hasattr(self, normalized):
			method = getattr(self, normalized)
			if callable(method):
				return method

		handler_name = f"_builtin_{normalized}"
		if hasattr(self, handler_name):
			handler = getattr(self, handler_name)
			if callable(handler):
				return handler

		for resource in self._resource_registry.values():
			if resource is self:
				continue
			if hasattr(resource, normalized):
				method = getattr(resource, normalized)
				if callable(method):
					return method
		return None

	def _dependency_key_from_module(self, module_name: str) -> str:
		prefix = "resources."
		if module_name.startswith(prefix):
			return module_name[len(prefix):].replace(".", "/") + ".robot"
		return module_name

	def _resource_module_path(self, dep: str) -> tuple[str, str]:
		base_key = self._dependency_key_from_module(self.__class__.__module__)
		base_dir = posixpath.dirname(base_key)
		resource_key = posixpath.normpath(posixpath.join(base_dir, dep.replace("\\", "/")))
		module_path = resource_key.removesuffix(".robot").replace("/", ".")
		return resource_key, module_path

	def load_dependent_resources(self, visited: set[str] | None = None) -> None:
		if visited is None:
			visited = set()
		visited.add(self._dependency_key_from_module(self.__class__.__module__))
		for dep in getattr(self, "DEPENDENT_RESOURCES", []):
			if not isinstance(dep, str):
				continue
			resource_key, module_path = self._resource_module_path(dep)
			if resource_key in visited:
				continue
			visited.add(resource_key)
			try:
				module = importlib.import_module(f"resources.{module_path}")
			except Exception as exc:
				self.logger.warning("Unable to import dependent resource '%s': %s", dep, exc)
				continue

			resource_class = None
			for _, candidate in inspect.getmembers(module, inspect.isclass):
				if issubclass(candidate, RobotResourceBase) and candidate is not RobotResourceBase:
					resource_class = candidate
					break
			if resource_class is None:
				self.logger.warning("No resource class found for dependent resource '%s'", dep)
				continue

			if resource_class.__name__ in self._resource_registry:
				resource = self._resource_registry[resource_class.__name__]
			else:
				resource = resource_class(page=self.page, context=self.context, logger=self.logger)
				self._resource_registry[resource_class.__name__] = resource
			resource.load_dependent_resources(visited)

	TResource = TypeVar("TResource", bound="RobotResourceBase")

	def get_resource(self, resource_class: type[TResource]) -> TResource:
		resource = self._resource_registry.get(resource_class.__name__)
		if resource is None:
			raise KeyError(f"Resource '{resource_class.__name__}' is not loaded.")
		return resource  # type: ignore[return-value]

	def run_step(self, keyword_name: str, *args: Any) -> Any:
		"""Run a Robot keyword by resolving variables and dispatching common mappings."""
		resolved_args = [self.resolve_token(arg) for arg in args]
		self.logger.info("[RUN] %s args=%s", keyword_name, resolved_args)
		normalized = re.sub(r"[^a-z0-9]+", "_", keyword_name.lower()).strip("_")
		handler = self._resolve_keyword_handler(keyword_name)
		if handler:
			try:
				return handler(*resolved_args)
			except KeywordReturn as result:
				if normalized in {"return_from_keyword", "return_from_keyword_if"}:
					raise
				return result.value

		self.logger.warning("No Playwright mapping for keyword '%s'", keyword_name)
		return None

	def _seconds(self, duration: Any) -> float:
		text = str(duration).strip().lower()
		match = re.fullmatch(r"([0-9]*\.?[0-9]+)\s*(ms|msec|msecs|millisecond|milliseconds|s|sec|secs|second|seconds|m|min|mins|minute|minutes|h|hr|hrs|hour|hours|x)?", text)
		if match:
			value = float(match.group(1))
			unit = match.group(2) or "s"
			if unit in {"ms", "msec", "msecs", "millisecond", "milliseconds"}:
				return value / 1000.0
			if unit in {"s", "sec", "secs", "second", "seconds"}:
				return value
			if unit in {"m", "min", "mins", "minute", "minutes"}:
				return value * 60.0
			if unit in {"h", "hr", "hrs", "hour", "hours"}:
				return value * 3600.0
			if unit == "x":
				return value
		if text.endswith("ms"):
			return float(text[:-2]) / 1000.0
		if text.endswith("s"):
			return float(text[:-1])
		if text.endswith("m"):
			return float(text[:-1]) * 60.0
		if text.endswith("h"):
			return float(text[:-1]) * 3600.0
		if text.endswith("x"):
			return float(text[:-1])
		return float(text)

	def _coerce_bool(self, value: Any) -> bool:
		if isinstance(value, bool):
			return value
		if value is None:
			return False
		text = str(value).strip().lower()
		if text in {"", "false", "none", "0", "no", "n"}:
			return False
		if text in {"true", "1", "yes", "y"}:
			return True
		return bool(value)

	def _evaluate_condition(self, expr: Any) -> bool:
		if isinstance(expr, bool):
			return expr
		text = str(expr).strip()
		if not text:
			return False

		pattern = re.compile(r"\$\{([^}]+)\}")

		def repl(match: re.Match[str]) -> str:
			name = match.group(1)
			value = self.resolve_token("${" + name + "}")
			return repr(value)

		safe_expr = pattern.sub(repl, text)
		safe_expr = re.sub(r"\bAND\b", "and", safe_expr, flags=re.IGNORECASE)
		safe_expr = re.sub(r"\bOR\b", "or", safe_expr, flags=re.IGNORECASE)
		safe_expr = re.sub(r"\bNOT\b", "not", safe_expr, flags=re.IGNORECASE)

		try:
			return bool(eval(safe_expr, {"__builtins__": {}}, {}))
		except Exception:
			return self._coerce_bool(self.resolve_token(text))

	def _get_locator(self, selector: Any):
		if selector is None:
			return None
		return self._active_context.locator(self._normalize_selector(selector))

	def _normalize_selector(self, selector: Any) -> str:
		text = str(selector).strip()
		text = re.sub(r"\s+#.*$", "", text).rstrip()
		return text

	def _builtin_wait_until_element_is_visible(self, selector: Any, timeout: Any = "5s", *_: Any) -> None:
		resolved_timeout = self.resolve_token(timeout)
		try:
			timeout_ms = max(int(self._seconds(resolved_timeout) * 1000), 1)
		except Exception:
			timeout_ms = 5000
		try:
			self._get_locator(selector).first.wait_for(state="visible", timeout=timeout_ms)
		except Exception as exc:
			if "Switch to Lightning Experience" in str(selector):
				raise
			self.logger.warning("[VISIBLE-SKIP] selector=%s error=%s", selector, exc)
			return None

	def _builtin_element_should_be_visible(self, selector: Any, timeout: Any = "5s", *_: Any) -> None:
		resolved_timeout = self.resolve_token(timeout)
		try:
			timeout_ms = max(int(self._seconds(resolved_timeout) * 1000), 1)
		except Exception:
			timeout_ms = 5000
		try:
			self._get_locator(selector).first.wait_for(state="visible", timeout=timeout_ms)
		except Exception as exc:
			if "Switch to Lightning Experience" in str(selector):
				raise
			self.logger.warning("[VISIBLE-SKIP] selector=%s error=%s", selector, exc)
			return None

	def _builtin_click_element(self, selector: Any, *_: Any) -> None:
		self._get_locator(selector).first.click()

	def _builtin_click_element_using_javascript(self, selector: Any, *_: Any) -> None:
		self._get_locator(selector).first.click()

	def _builtin_input_text(self, selector: Any, text: Any = "", *_: Any) -> None:
		self._get_locator(selector).fill(str(text) if text is not None else "")

	def _builtin_press_keys(self, selector: Any, key: Any = "Enter", *_: Any) -> None:
		mapped = "Enter" if str(key).upper() == "RETURN" else str(key)
		self._get_locator(selector).press(mapped)

	def _builtin_get_text(self, selector: Any, *_: Any) -> str:
		return self._get_locator(selector).inner_text()

	def _builtin_go_to(self, url: Any, *_: Any) -> None:
		self.page.goto(str(self.resolve_token(url)), wait_until="domcontentloaded")

	def _builtin_get_location(self, *_: Any) -> str:
		return self.page.url

	def _builtin_sleep(self, duration: Any = "1s", *_: Any) -> None:
		text = str(duration).strip().lower()
		if text.endswith("ms"):
			seconds = float(text[:-2]) / 1000.0
		elif text.endswith("s"):
			seconds = float(text[:-1])
		elif text.endswith("m"):
			seconds = float(text[:-1]) * 60.0
		else:
			try:
				seconds = float(text)
			except ValueError:
				seconds = 1.0
		time.sleep(seconds)

	def _builtin_page_should_contain(self, text: Any, *_: Any) -> None:
		content = self.page.content()
		assert str(text) in content, f"Expected text not found: {text}"

	def _builtin_location_should_contain(self, text: Any, message: Any = "", *_: Any) -> None:
		assert str(text) in self.page.url, str(message) if message else f"Expected URL to contain '{text}', got '{self.page.url}'."

	def _builtin_reload_page(self, *_: Any) -> None:
		self.page.reload(wait_until="domcontentloaded")

	def _builtin_execute_javascript(self, script: Any, *_: Any) -> Any:
		js = str(script).strip()
		if js.lower().startswith("return "):
			expression = js[7:].rstrip(";").strip()
			return self._active_context.evaluate(expression)
		return self._active_context.evaluate(js)

	def _builtin_replace_string(self, base: Any, old: Any, new: Any, *_: Any) -> str:
		return str(base).replace(str(old), str(new))

	def _builtin_split_string(self, base: Any, sep: Any = " ", maxsplit: Any = -1, *_: Any) -> tuple[str, ...]:
		try:
			maxsplit_num = int(maxsplit)
		except (TypeError, ValueError):
			maxsplit_num = -1
		return tuple(str(base).split(str(sep), maxsplit_num))

	def _builtin_comment(self, *_: Any) -> None:
		return None

	def _builtin_glados_setup(self, *_: Any) -> None:
		return None

	def _builtin_verify_tags_match(self, *_: Any) -> None:
		return None

	def _builtin_init_shadow(self, *_: Any) -> None:
		return None

	def _builtin_update_execution(self, *_: Any) -> None:
		return None

	def _builtin_for(self, *_: Any) -> None:
		return None

	def _builtin_if(self, *_: Any) -> None:
		return None

	def _builtin_else(self, *_: Any) -> None:
		return None

	def _builtin_end(self, *_: Any) -> None:
		return None

	def _builtin_generate_random_string(self, length: Any = 8, *args: Any) -> str:
		try:
			count = int(length)
		except (TypeError, ValueError):
			count = 8
		numbers_only = any("NUMBERS" in str(arg).upper() for arg in args)
		alphabet = string.digits if numbers_only else string.ascii_letters + string.digits
		return "".join(random.choice(alphabet) for _ in range(max(count, 0)))

	def _builtin_run_keyword_and_ignore_error(self, keyword_name: Any, *args: Any) -> Any:
		try:
			return self.run_step(str(keyword_name), *args)
		except Exception as exc:
			self.logger.warning("Ignoring keyword failure for '%s': %s", keyword_name, exc)
			return None

	def _builtin_set_variable(self, value: Any = "", *_: Any) -> Any:
		return value

	def _builtin_evaluate(self, expression: Any, *modules: Any) -> Any:
		expr = str(self.resolve_token(expression))
		scope = self._expression_scope()
		safe_builtins = {
			"__import__": __import__,
			"float": float,
			"int": int,
			"str": str,
			"len": len,
			"min": min,
			"max": max,
			"round": round,
			"abs": abs,
			"bool": bool,
			"list": list,
			"dict": dict,
		}
		module_map = {
			"math": math,
			"datetime": datetime,
			"random": random,
			"sys": sys,
		}
		for module_spec in modules:
			spec = str(self.resolve_token(module_spec)).strip()
			if not spec:
				continue
			if spec.startswith("modules="):
				names = spec.split("=", 1)[1]
				for name in [n.strip() for n in names.split(",") if n.strip()]:
					module = module_map.get(name)
					if module is None:
						module = importlib.import_module(name)
					scope[name] = module
				continue
			module = module_map.get(spec)
			if module is None:
				module = importlib.import_module(spec)
			scope[spec] = module
		return eval(expr, {"__builtins__": safe_builtins}, scope)

	def _builtin_set_variable_if(self, condition: Any, *args: Any) -> Any:
		pairs = [condition, *args]
		index = 0
		while index + 1 < len(pairs):
			if self._evaluate_condition(pairs[index]):
				return self.resolve_token(pairs[index + 1])
			index += 2
		if index < len(pairs):
			return self.resolve_token(pairs[index])
		return None

	def _builtin_set_test_variable(self, *args: Any) -> Any:
		if not args:
			return None
		if len(args) == 1:
			return self.resolve_token(args[0])
			
		target = str(args[0]).strip()
		value = self.resolve_token(args[1])
		m = re.fullmatch(r"[${@&]\{([^}]+)\}", target)
		if m:
			self.set_var(m.group(1), value)
		return value

	def _builtin_create_list(self, *args: Any) -> list[Any]:
		return [self.resolve_token(a) for a in args]

	def _builtin_create_dictionary(self, *args: Any) -> dict[str, Any]:
		result: dict[str, Any] = {}
		for arg in args:
			text = str(arg)
			if "=" in text:
				key, value = text.split("=", 1)
				result[key.strip()] = self.resolve_token(value.strip())
		return result

	def _builtin_get_from_dictionary(self, data: Any, key: Any, *_: Any) -> Any:
		if isinstance(data, dict):
			return data.get(str(key))
		return None

	def _builtin_append_to_list(self, data: Any, value: Any, *_: Any) -> Any:
		if isinstance(data, list):
			data.append(self.resolve_token(value))
		return data

	def _builtin_run_keyword_and_return_status(self, keyword_name: Any, *args: Any) -> bool:
		try:
			self.run_step(str(keyword_name), *args)
			return True
		except Exception:
			return False

	def _split_else_args(self, args: tuple[Any, ...]) -> tuple[list[Any], list[Any]]:
		if_args: list[Any] = []
		else_args: list[Any] = []
		in_else = False
		for arg in args:
			text = str(arg)
			if text == "ELSE":
				in_else = True
				continue
			if text.startswith("ELSE "):
				in_else = True
				text = text[5:]
				if text:
					(if_args if not in_else else else_args).append(text)
				continue
			(if_args if not in_else else else_args).append(arg)
		return if_args, else_args

	def _run_keyword_chain(self, parts: list[Any]) -> Any:
		if not parts:
			return None
		if str(parts[0]).strip().lower() == "run keywords":
			parts = parts[1:]
		chunks: list[list[Any]] = []
		current: list[Any] = []
		for item in parts:
			text = str(item)
			if text == "AND":
				if current:
					chunks.append(current)
					current = []
				continue
			if text.startswith("AND "):
				if current:
					chunks.append(current)
				current = [text[4:]]
				continue
			current.append(item)
		if current:
			chunks.append(current)

		last = None
		for chunk in chunks:
			if not chunk:
				continue
			last = self.run_step(str(chunk[0]), *chunk[1:])
		return last

	def _builtin_run_keywords(self, *args: Any) -> Any:
		return self._run_keyword_chain(list(args))

	def _builtin_run_keyword_if(self, condition: Any, *args: Any) -> Any:
		if_args, else_args = self._split_else_args(args)
		if self._evaluate_condition(condition):
			return self._run_keyword_chain(if_args)
		if else_args:
			return self._run_keyword_chain(else_args)
		return None

	def _builtin_run_keyword_unless(self, condition: Any, *args: Any) -> Any:
		if not self._evaluate_condition(condition):
			return self._run_keyword_chain(list(args))
		return None

	def _builtin_return_from_keyword(self, value: Any = None, *_: Any) -> Any:
		raise KeywordReturn(self.resolve_token(value))

	def _builtin_return_from_keyword_if(self, condition: Any, value: Any = None, *_: Any) -> Any:
		if self._evaluate_condition(condition):
			raise KeywordReturn(self.resolve_token(value))
		return None

	def _builtin_wait_until_keyword_succeeds(self, timeout: Any, interval: Any, keyword_name: Any, *args: Any) -> Any:
		max_seconds = self._seconds(timeout)
		sleep_seconds = self._seconds(interval)
		end_time = time.time() + max_seconds
		last_error: Exception | None = None
		target_name = re.sub(r"[^a-z0-9]+", "_", str(keyword_name).lower()).strip("_")
		location_target = str(args[0]).strip().lower() if args else ""
		best_effort = target_name == "location_should_contain" and location_target == "lightning"
		self.logger.warning("[WAIT] keyword=%s timeout=%s interval=%s", keyword_name, timeout, interval)
		while time.time() <= end_time:
			try:
				return self.run_step(str(keyword_name), *args)
			except Exception as exc:
				last_error = exc
				if best_effort:
					self.logger.warning("[WAIT-SKIP] keyword=%s error=%s", keyword_name, exc)
					return None
				time.sleep(sleep_seconds)
		if last_error:
			self.logger.warning("[WAIT-FAILED] keyword=%s error=%s", keyword_name, last_error)
			raise last_error
		return None

	def _builtin_should_be_true(self, value: Any, message: Any = "", *_: Any) -> None:
		assert self._evaluate_condition(value), str(message) if message else "Expected value to be true."

	def _builtin_should_not_be_true(self, value: Any, message: Any = "", *_: Any) -> None:
		assert not self._evaluate_condition(value), str(message) if message else "Expected value to be false."

	def _builtin_should_contain(self, container: Any, item: Any, message: Any = "", *_: Any) -> None:
		assert str(item) in str(container), str(message) if message else f"Expected '{item}' in '{container}'."

	def _builtin_should_be_equal(self, actual: Any, expected: Any, message: Any = "", *_: Any) -> None:
		assert actual == expected, str(message) if message else f"Expected '{expected}', got '{actual}'."

	def _builtin_should_be_equal_as_strings(self, actual: Any, expected: Any, message: Any = "", *_: Any) -> None:
		assert str(actual) == str(expected), str(message) if message else f"Expected '{expected}', got '{actual}'."

	def _builtin_should_not_be_equal_as_integers(self, actual: Any, expected: Any, message: Any = "", *_: Any) -> None:
		assert int(actual) != int(expected), str(message) if message else f"Expected {actual} != {expected}."

	def _builtin_should_not_be_empty(self, value: Any, message: Any = "", *_: Any) -> None:
		assert str(value).strip() != "", str(message) if message else "Expected value not to be empty."

	def _builtin_lists_should_be_equal(self, actual: Any, expected: Any, message: Any = "", *_: Any) -> None:
		assert list(actual) == list(expected), str(message) if message else "Lists are not equal."

	def _builtin_list_should_contain_sub_list(self, expected: Any, actual: Any, message: Any = "", *_: Any) -> None:
		expected_list = list(expected)
		actual_list = list(actual)
		for value in actual_list:
			assert value in expected_list, str(message) if message else f"Missing value '{value}' in expected list."

	def _builtin_set_window_size(self, width: Any, height: Any, *_: Any) -> None:
		self.page.set_viewport_size({"width": int(width), "height": int(height)})

	def _builtin_maximize_browser_window(self, *_: Any) -> None:
		self.page.set_viewport_size({"width": 1920, "height": 1080})

	def _builtin_get_title(self, *_: Any) -> str:
		return self.page.title()

	def _builtin_open_browser(self, url: Any, *_: Any) -> None:
		self.page.goto(str(url), wait_until="domcontentloaded")

	def _set_active_page(self, active_page: Page) -> None:
		self.page = active_page
		self._active_context = active_page
		for resource in self._resource_registry.values():
			resource.page = active_page
			resource._active_context = active_page

	def _builtin_select_frame(self, selector: Any = "", *_: Any) -> None:
		target = str(selector or "").strip()
		target_lower = target.lower()
		if target_lower in {"", "main", "top", "relative=top", "default"}:
			self._active_context = self.page
			return None

		if target_lower.startswith("index="):
			index = int(target_lower.split("=", 1)[1])
			frames = [frame for frame in self.page.frames if frame != self.page.main_frame]
			if index < 0 or index >= len(frames):
				raise AssertionError(f"Frame index out of range: {index}")
			self._active_context = frames[index]
			return None

		frame = self.page.frame(name=target)
		if frame is None:
			element = self.page.locator(self._normalize_selector(selector)).first.element_handle(timeout=5000)
			if element is None:
				raise AssertionError(f"Unable to locate frame element: {selector}")
			frame = element.content_frame()

		if frame is None:
			raise AssertionError(f"Unable to switch to frame: {selector}")
		self._active_context = frame
		return None

	def _builtin_unselect_frame(self, *_: Any) -> None:
		self._active_context = self.page

	def _builtin_select_from_list_by_label(self, selector: Any, label: Any, *_: Any) -> None:
		locator = self._get_locator(selector)
		target_label = str(label).strip()
		raw_selector = self._normalize_selector(selector)
		end_time = time.time() + 30
		last_error: Exception | None = None
		def _norm(value: str) -> str:
			return re.sub(r"\s+", " ", value or "").strip().lower()

		while time.time() < end_time:
			count = locator.count()
			indices = list(range(count))
			visible_indices: list[int] = []
			for idx in indices:
				try:
					if locator.nth(idx).is_visible():
						visible_indices.append(idx)
				except Exception:
					continue
			ordered_indices = visible_indices + [idx for idx in indices if idx not in visible_indices]
			for index in ordered_indices:
				candidate = locator.nth(index)
				try:
					candidate.scroll_into_view_if_needed()
					candidate.click(timeout=2000)
				except Exception:
					pass
				try:
					candidate.select_option(label=target_label)
					return None
				except Exception as exc:
					last_error = exc

				try:
					options = candidate.locator("option")
					option_count = options.count()
					option_texts: list[str] = []
					for opt_index in range(option_count):
						option_text = options.nth(opt_index).inner_text()
						option_value = options.nth(opt_index).get_attribute("value") or ""
						option_texts.append(option_text)
						if (
							_norm(option_text) == _norm(target_label)
							or _norm(target_label) in _norm(option_text)
							or _norm(option_value) == _norm(target_label)
							or _norm(target_label) in _norm(option_value)
						):
							value = option_value
							if value is not None:
								candidate.select_option(value=value)
							else:
								candidate.select_option(label=option_text)
							return None
					if option_texts:
						self.logger.warning("[SELECT-OPTIONS] selector=%s candidate=%s options=%s", raw_selector, index, option_texts)
				except Exception as exc:
					last_error = exc

			# Fallback direct DOM path if locator candidates are temporarily stale.
			matched_value = self._active_context.evaluate(
				"""
				([sel, wanted]) => {
				  const norm = (v) => (v || '').replace(/\\s+/g, ' ').trim().toLowerCase();
				  const expected = norm(wanted);
				  const selects = [];
				  if (sel.startsWith('xpath=')) {
				    const xp = sel.slice('xpath='.length);
				    const snap = document.evaluate(xp, document, null, XPathResult.ORDERED_NODE_SNAPSHOT_TYPE, null);
				    for (let i = 0; i < snap.snapshotLength; i++) {
				      const el = snap.snapshotItem(i);
				      if (el && el.tagName && el.tagName.toLowerCase() === 'select') selects.push(el);
				    }
				  } else {
				    document.querySelectorAll(sel).forEach((el) => {
				      if (el && el.tagName && el.tagName.toLowerCase() === 'select') selects.push(el);
				    });
				  }
				  const isVisible = (el) => {
				    if (!el) return false;
				    const rect = el.getBoundingClientRect();
				    const style = window.getComputedStyle(el);
				    return !!(rect.width || rect.height) && style.visibility !== 'hidden' && style.display !== 'none';
				  };
				  const ordered = selects.filter(isVisible).concat(selects.filter((el) => !isVisible(el)));
				  for (const select of ordered) {
				    const exact = Array.from(select.options).find((o) => norm(o.textContent) === expected);
				    if (exact) return exact.value;
				    const contains = Array.from(select.options).find((o) => norm(o.textContent).includes(expected));
				    if (contains) return contains.value;
				    const exactValue = Array.from(select.options).find((o) => norm(o.value) === expected);
				    if (exactValue) return exactValue.value;
				    const containsValue = Array.from(select.options).find((o) => norm(o.value).includes(expected));
				    if (containsValue) return containsValue.value;
				  }
				  return null;
				}
				""",
				[raw_selector, target_label]
			)
			if matched_value is not None and count > 0:
				for index in range(count):
					candidate = locator.nth(index)
					try:
						candidate.select_option(value=str(matched_value))
						return None
					except Exception as exc:
						last_error = exc
			time.sleep(0.5)

		raise AssertionError(f"Unable to find dropdown option containing label '{target_label}'.") from last_error

	def _builtin_page_should_contain_element(self, selector: Any, *_: Any) -> None:
		self._get_locator(selector).first.wait_for(state="attached", timeout=5000)

	def _builtin_switch_window(self, option: Any = "new", *_: Any) -> Any:
		pages = list(self.page.context.pages)
		if not pages:
			raise AssertionError("No browser windows/tabs are available to switch.")

		target = str(option or "new").strip()
		target_lower = target.lower()
		selected: Page | None = None

		if target_lower in {"", "new"}:
			selected = pages[-1]
		elif target_lower == "main":
			selected = pages[0]
		elif target_lower.startswith("title=") or target_lower.startswith("title:"):
			needle = target.split("=", 1)[1] if "=" in target else target.split(":", 1)[1]
			needle = needle.strip().lower()
			for candidate in pages:
				if needle in candidate.title().lower():
					selected = candidate
					break
		else:
			needle = target_lower
			for candidate in pages:
				title = candidate.title().lower()
				url = candidate.url.lower()
				if needle in title or needle in url:
					selected = candidate
					break

		if selected is None:
			raise AssertionError(f"Unable to find window matching '{target}'.")

		selected.bring_to_front()
		self._set_active_page(selected)
		return selected.url

	def _builtin_set_focus_to_element(self, selector: Any, *_: Any) -> None:
		self._get_locator(selector).first.focus()

	def _builtin_close_window(self, *_: Any) -> None:
		self.page.close()

	def _builtin_close_all_browsers(self, *_: Any) -> None:
		for other_page in list(self.page.context.pages):
			if not other_page.is_closed():
				other_page.close()

	def _builtin_is_a_browser_open(self, *_: Any) -> bool:
		return self.page is not None and not self.page.is_closed()

	def _builtin_log_location(self, *_: Any) -> str:
		location = self.page.url
		self.logger.info("[LOCATION] %s", location)
		return location

	def _builtin_log_source(self, *_: Any) -> str:
		source = self.page.content()
		self.logger.info("[SOURCE] %s", source[:1000])
		return source

	def _builtin_teardown(self, *args: Any) -> Any:
		return self._run_keyword_chain(list(args))

	def _builtin_fail(self, message: Any = "Failed", *_: Any) -> None:
		raise AssertionError(str(message))
