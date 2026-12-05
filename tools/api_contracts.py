"""Seedream request contracts used by the Dify tools."""

TASK_PATH = "/seedream/tasks"

# Public /seedream/images OpenAPI row 86ad30f3-0bc8-4b9b-b019-b9fa5b05672e.
IMAGE_SCHEMA = {
    "type": "object",
    "allOf": [
        {
            "oneOf": [
                {
                    "not": {
                        "anyOf": [
                            {"required": ["sequential_image_generation"]},
                            {"required": ["stream"]},
                            {"required": ["tools"]},
                            {"required": ["background"]},
                        ]
                    },
                    "required": ["image", "layer_decomposition"],
                    "properties": {
                        "size": {"type": "string", "pattern": "^(auto|1K|1\\.5K|2K)$"},
                        "image": {
                            "oneOf": [
                                {"type": "string"},
                                {
                                    "type": "array",
                                    "items": {"type": "string"},
                                    "maxItems": 1,
                                    "minItems": 1,
                                },
                            ]
                        },
                        "model": {"enum": ["doubao-seedream-5-5-261028"]},
                        "response_format": {"enum": ["url"]},
                        "layer_decomposition": {"enum": [True]},
                    },
                },
                {
                    "not": {
                        "anyOf": [
                            {"required": ["sequential_image_generation"]},
                            {"required": ["stream"]},
                            {"required": ["tools"]},
                            {"required": ["layer_decomposition_options"]},
                        ]
                    },
                    "required": ["prompt"],
                    "properties": {
                        "size": {"type": "string", "pattern": "^(1K|1\\.5K|2K|[0-9]+x[0-9]+)$"},
                        "image": {
                            "oneOf": [
                                {"type": "string"},
                                {"type": "array", "items": {"type": "string"}, "maxItems": 10},
                            ]
                        },
                        "model": {"enum": ["doubao-seedream-5-5-261028"]},
                        "background": {"enum": ["auto", "transparent", "opaque"]},
                        "layer_decomposition": {"enum": [False]},
                        "optimize_prompt_options": {"properties": {"mode": {"enum": ["standard"]}}},
                    },
                },
                {
                    "not": {
                        "anyOf": [
                            {"required": ["sequential_image_generation"]},
                            {"required": ["stream"]},
                            {"required": ["tools"]},
                            {"required": ["background"]},
                            {"required": ["layer_decomposition_options"]},
                        ]
                    },
                    "required": ["image", "layer_decomposition"],
                    "properties": {
                        "size": {"type": "string", "pattern": "^(auto|1K|1\\.5K|2K)$"},
                        "image": {
                            "oneOf": [
                                {"type": "string"},
                                {
                                    "type": "array",
                                    "items": {"type": "string"},
                                    "maxItems": 1,
                                    "minItems": 1,
                                },
                            ]
                        },
                        "model": {"enum": ["doubao-seedream-5-0-flash-260915"]},
                        "response_format": {"enum": ["url"]},
                        "layer_decomposition": {"enum": [True]},
                    },
                },
                {
                    "not": {
                        "anyOf": [
                            {"required": ["sequential_image_generation"]},
                            {"required": ["stream"]},
                            {"required": ["tools"]},
                            {"required": ["layer_decomposition_options"]},
                        ]
                    },
                    "required": ["prompt"],
                    "properties": {
                        "size": {"type": "string", "pattern": "^(1K|1\\.5K|2K|[0-9]+x[0-9]+)$"},
                        "image": {
                            "oneOf": [
                                {"type": "string"},
                                {"type": "array", "items": {"type": "string"}, "maxItems": 10},
                            ]
                        },
                        "model": {"enum": ["doubao-seedream-5-0-flash-260915"]},
                        "background": {"enum": ["transparent", "opaque"]},
                        "layer_decomposition": {"enum": [False]},
                        "optimize_prompt_options": {"properties": {"mode": {"enum": ["standard"]}}},
                    },
                },
                {
                    "not": {
                        "anyOf": [
                            {"required": ["sequential_image_generation"]},
                            {"required": ["stream"]},
                            {"required": ["tools"]},
                            {"required": ["background"]},
                            {"required": ["layer_decomposition_options"]},
                        ]
                    },
                    "required": ["image", "layer_decomposition"],
                    "properties": {
                        "size": {"type": "string", "pattern": "^(auto|1K|1\\.5K|2K)$"},
                        "model": {"enum": ["doubao-seedream-5-0-pro-260628"]},
                        "layer_decomposition": {"enum": [True]},
                    },
                },
                {
                    "not": {
                        "anyOf": [
                            {"required": ["sequential_image_generation"]},
                            {"required": ["stream"]},
                            {"required": ["tools"]},
                            {"required": ["layer_decomposition_options"]},
                        ]
                    },
                    "required": ["prompt"],
                    "properties": {
                        "size": {"type": "string", "pattern": "^(1K|1\\.5K|2K|[0-9]+x[0-9]+)$"},
                        "image": {
                            "oneOf": [
                                {"type": "string"},
                                {"type": "array", "items": {"type": "string"}, "maxItems": 10},
                            ]
                        },
                        "model": {"enum": ["doubao-seedream-5-0-pro-260628"]},
                        "background": {"enum": ["transparent", "opaque"]},
                        "layer_decomposition": {"enum": [False]},
                    },
                },
                {
                    "not": {
                        "anyOf": [
                            {"required": ["layer_decomposition"]},
                            {"required": ["background"]},
                            {"required": ["layer_decomposition_options"]},
                        ]
                    },
                    "required": ["prompt"],
                    "properties": {
                        "size": {"type": "string", "pattern": "^(2K|3K|4K|[0-9]+x[0-9]+)$"},
                        "model": {"enum": ["doubao-seedream-5-0-lite-260128"]},
                        "optimize_prompt_options": {
                            "type": "object",
                            "properties": {"mode": {"enum": ["standard"]}},
                        },
                    },
                },
                {
                    "not": {
                        "anyOf": [
                            {"required": ["layer_decomposition"]},
                            {"required": ["background"]},
                            {"required": ["output_format"]},
                            {"required": ["tools"]},
                            {"required": ["layer_decomposition_options"]},
                        ]
                    },
                    "required": ["prompt"],
                    "properties": {
                        "model": {
                            "enum": ["doubao-seedream-4-0-250828", "doubao-seedream-4-5-251128"]
                        }
                    },
                },
            ]
        }
    ],
    "required": ["model"],
    "properties": {
        "size": {"type": "string", "pattern": "^(1K|1\\.5K|2K|3K|4K|auto|[0-9]+x[0-9]+)$"},
        "async": {"type": "boolean"},
        "image": {
            "oneOf": [
                {"type": "string"},
                {"type": "array", "items": {"type": "string"}, "maxItems": 14},
            ]
        },
        "model": {
            "enum": [
                "doubao-seedream-5-0-pro-260628",
                "doubao-seedream-5-0-lite-260128",
                "doubao-seedream-5-5-261028",
                "doubao-seedream-5-0-flash-260915",
                "doubao-seedream-4-0-250828",
                "doubao-seedream-4-5-251128",
            ],
            "type": "string",
        },
        "tools": {
            "type": "array",
            "items": {
                "type": "object",
                "properties": {"type": {"enum": ["web_search"], "type": "string"}},
            },
        },
        "prompt": {"type": "string"},
        "stream": {"type": "boolean"},
        "watermark": {"type": "boolean"},
        "background": {"enum": ["auto", "transparent", "opaque"], "type": "string"},
        "callback_url": {"type": "string"},
        "output_format": {"enum": ["jpeg", "png"], "type": "string"},
        "response_format": {"enum": ["url", "b64_json"], "type": "string"},
        "layer_decomposition": {"type": "boolean"},
        "optimize_prompt_options": {
            "type": "object",
            "properties": {"mode": {"enum": ["standard", "fast"], "type": "string"}},
        },
        "layer_decomposition_options": {
            "type": "object",
            "properties": {
                "max_images": {"type": "integer", "maximum": 100, "minimum": 2},
                "text_recognition": {"type": "boolean"},
            },
        },
        "sequential_image_generation": {"enum": ["auto", "disabled"], "type": "string"},
        "sequential_image_generation_options": {
            "type": "object",
            "properties": {"max_images": {"type": "integer", "maximum": 15, "minimum": 1}},
        },
    },
}

IMAGE_REQUEST = {
    "method": "POST",
    "path": "/seedream/images",
    "schema": IMAGE_SCHEMA,
    "properties": IMAGE_SCHEMA["properties"],
    "parameters": [],
    "allow_empty": [],
    "query_actions": [],
    "media_response": True,
}

IMAGE_DEFAULTS = {
    "model": "doubao-seedream-5-0-lite-260128",
    "size": "2K",
    "response_format": "url",
}

ENDPOINTS = {
    "seedream_generate_image": {
        **IMAGE_REQUEST,
        "operation": "generate",
        "defaults": IMAGE_DEFAULTS,
    },
    "seedream_edit_image": {
        **IMAGE_REQUEST,
        "operation": "edit",
        "defaults": IMAGE_DEFAULTS,
    },
    "seedream_decompose_image": {
        **IMAGE_REQUEST,
        "operation": "decompose",
        "defaults": {
            "model": "doubao-seedream-5-0-pro-260628",
            "size": "auto",
            "response_format": "url",
        },
        "fixed": {"layer_decomposition": True},
    },
    "seedream_task_retrieve": {
        "method": "POST",
        "path": "/seedream/tasks",
        "operation": "task",
        "schema": {
            "type": "object",
            "properties": {
                "id": {"type": "string"},
                "ids": {"type": "array", "items": {"type": "string"}},
                "action": {"enum": ["retrieve", "retrieve_batch"], "type": "string"},
            },
        },
        "properties": {
            "id": {"type": "string"},
            "ids": {"type": "array", "items": {"type": "string"}},
            "action": {"enum": ["retrieve", "retrieve_batch"], "type": "string"},
        },
        "parameters": [],
        "defaults": {"wait_seconds": 0},
        "fixed": {},
        "allow_empty": [],
        "query_actions": ["retrieve", "retrieve_batch", "list", "presets"],
        "media_response": False,
    },
    "seedream_tasks_retrieve_batch": {
        "method": "POST",
        "path": "/seedream/tasks",
        "operation": "batch",
        "schema": {
            "type": "object",
            "properties": {
                "id": {"type": "string"},
                "ids": {"type": "array", "items": {"type": "string"}, "minItems": 1},
                "action": {"enum": ["retrieve", "retrieve_batch"], "type": "string"},
            },
            "required": ["action", "ids"],
        },
        "properties": {
            "id": {"type": "string"},
            "ids": {"type": "array", "items": {"type": "string"}, "minItems": 1},
            "action": {"enum": ["retrieve", "retrieve_batch"], "type": "string"},
        },
        "parameters": [],
        "defaults": {},
        "fixed": {"action": "retrieve_batch"},
        "allow_empty": [],
        "query_actions": ["retrieve", "retrieve_batch", "list", "presets"],
        "media_response": False,
    },
}
