#!/usr/bin/env python3
"""Temporary bridge script.
See framework/scripts/mbedtls_framework/abi_check.py for detailed documentation.
"""

# Copyright The Mbed TLS Contributors
# SPDX-License-Identifier: Apache-2.0 OR GPL-2.0-or-later

import framework_scripts_path # pylint: disable=unused-import
from mbedtls_framework import abi_check

if __name__ == "__main__":
    abi_check.run_main()
