# Copyright 2021 Canonical Ltd.  This software is licensed under the
# GNU General Public License version 3 (see the file LICENSE).

import pytest
from craft_providers.bases.ubuntu import BuilddBaseAlias
from testtools import TestCase

from lpci.config import PackageSuite
from lpci.providers._buildd import (
    SERIES_TO_BUILDD_IMAGE_ALIAS,
    LPCIBuilddBaseConfiguration,
)


class TestLPCIBuilddBaseConfiguration(TestCase):
    def test_compare_configuration_with_other_type(self):
        """The configuration should only be comparable to its own type."""
        with pytest.raises(TypeError):
            "foo" == LPCIBuilddBaseConfiguration(
                alias=BuilddBaseAlias.FOCAL,
            )

    def test_series_to_buildd_image_alias(self):
        alias_mapping = {
            "16.04": BuilddBaseAlias.XENIAL.value,
            "18.04": BuilddBaseAlias.BIONIC.value,
            "20.04": BuilddBaseAlias.FOCAL.value,
            "22.04": BuilddBaseAlias.JAMMY.value,
            "24.04": BuilddBaseAlias.NOBLE.value,
            "25.04": BuilddBaseAlias.PLUCKY.value,
            "25.10": BuilddBaseAlias.QUESTING.value,
            "26.04": BuilddBaseAlias.RESOLUTE.value,
            "devel": BuilddBaseAlias.DEVEL.value,
        }
        for k, v in alias_mapping.items():
            self.assertEqual(k, v)
        self.assertEqual(len(BuilddBaseAlias), len(alias_mapping))

    def test_all_buildd_aliases_supported_in_package_suite(self):
        """Every series in SERIES_TO_BUILDD_IMAGE_ALIAS
        must be in PackageSuite."""
        package_suite_values = {suite.value for suite in PackageSuite}
        for series in SERIES_TO_BUILDD_IMAGE_ALIAS:
            if series != "devel":
                self.assertIn(series, package_suite_values)
