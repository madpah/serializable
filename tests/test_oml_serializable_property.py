# This file is part of py-serializable
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.
#
# SPDX-License-Identifier: Apache-2.0
# Copyright (c) Paul Horton. All Rights Reserved.
import datetime
import json
import sys
from io import StringIO
from typing import List, Optional, Set
from unittest import TestCase, skipIf

import py_serializable
from py_serializable import ObjectMetadataLibrary, XmlArraySerializationType
from py_serializable.helpers import Iso8601Date
from tests.model import BookEdition

if sys.version_info >= (3, 9):
    @py_serializable.serializable_class
    class _DeferredNativeContainer:

        def __init__(self, *, items: Optional[list['_DeferredNativeItem']] = None) -> None:
            self._items = list(items or ())

        @property
        @py_serializable.xml_array(XmlArraySerializationType.FLAT, 'item')
        def items(self) -> list['_DeferredNativeItem']:
            return self._items

    @py_serializable.serializable_class
    class _DeferredNativeItem:

        def __init__(self, *, label: str) -> None:
            self._label = label

        @property
        def label(self) -> str:
            return self._label

        def __eq__(self, other: object) -> bool:
            return isinstance(other, _DeferredNativeItem) and other.label == self.label

        def __hash__(self) -> int:
            return hash(self.label)


class TestOmlSerializableProperty(TestCase):

    def test_simple_primitive_1(self) -> None:
        sp = ObjectMetadataLibrary.SerializableProperty(
            prop_name='name', prop_type=str, custom_names={}
        )
        self.assertEqual(sp.name, 'name')
        self.assertEqual(sp.type_, str)
        self.assertEqual(sp.concrete_type, str)
        self.assertDictEqual(sp.custom_names, {})
        self.assertIsNone(sp.custom_type)
        self.assertFalse(sp.is_array)
        self.assertFalse(sp.is_enum)
        self.assertFalse(sp.is_optional)
        self.assertFalse(sp.is_xml_attribute)
        self.assertTrue(sp.is_primitive_type())
        self.assertFalse(sp.is_helper_type())

    def test_optional_simple_primitive_1(self) -> None:
        sp = ObjectMetadataLibrary.SerializableProperty(
            prop_name='name', prop_type=Optional[str], custom_names={}
        )
        self.assertEqual(sp.name, 'name')
        self.assertEqual(sp.type_, Optional[str])
        self.assertEqual(sp.concrete_type, str)
        self.assertDictEqual(sp.custom_names, {})
        self.assertIsNone(sp.custom_type)
        self.assertFalse(sp.is_array)
        self.assertFalse(sp.is_enum)
        self.assertTrue(sp.is_optional)
        self.assertFalse(sp.is_xml_attribute)
        self.assertTrue(sp.is_primitive_type())
        self.assertFalse(sp.is_helper_type())

    def test_iterable_primitive_1(self) -> None:
        sp = ObjectMetadataLibrary.SerializableProperty(
            prop_name='name', prop_type=List[str], custom_names={}
        )
        self.assertEqual(sp.name, 'name')
        self.assertEqual(sp.type_, List[str])
        self.assertEqual(sp.concrete_type, str)
        self.assertDictEqual(sp.custom_names, {})
        self.assertIsNone(sp.custom_type)
        self.assertTrue(sp.is_array)
        self.assertFalse(sp.is_enum)
        self.assertFalse(sp.is_optional)
        self.assertFalse(sp.is_xml_attribute)
        self.assertTrue(sp.is_primitive_type())
        self.assertFalse(sp.is_helper_type())

    def test_optional_iterable_primitive_1(self) -> None:
        sp = ObjectMetadataLibrary.SerializableProperty(
            prop_name='name', prop_type=Optional[List[str]], custom_names={}
        )
        self.assertEqual(sp.name, 'name')
        self.assertEqual(sp.type_, Optional[List[str]])
        self.assertEqual(sp.concrete_type, str)
        self.assertDictEqual(sp.custom_names, {})
        self.assertIsNone(sp.custom_type)
        self.assertTrue(sp.is_array)
        self.assertFalse(sp.is_enum)
        self.assertTrue(sp.is_optional)
        self.assertFalse(sp.is_xml_attribute)
        self.assertTrue(sp.is_primitive_type())
        self.assertFalse(sp.is_helper_type())

    def test_sorted_set_1(self) -> None:
        sp = ObjectMetadataLibrary.SerializableProperty(
            prop_name='name', prop_type='SortedSet[BookEdition]', custom_names={}
        )
        self.assertEqual(sp.name, 'name')
        self.assertEqual(sp.type_, Set[BookEdition])
        self.assertEqual(sp.concrete_type, BookEdition)
        self.assertDictEqual(sp.custom_names, {})
        self.assertIsNone(sp.custom_type)
        self.assertTrue(sp.is_array)
        self.assertFalse(sp.is_enum)
        self.assertFalse(sp.is_optional)
        self.assertFalse(sp.is_xml_attribute)
        self.assertFalse(sp.is_primitive_type())
        self.assertFalse(sp.is_helper_type())

    def test_sorted_set_2(self) -> None:
        sp = ObjectMetadataLibrary.SerializableProperty(
            prop_name='name', prop_type="SortedSet['BookEdition']", custom_names={}
        )
        self.assertEqual(sp.name, 'name')
        self.assertEqual(sp.type_, Set[BookEdition])
        self.assertEqual(sp.concrete_type, BookEdition)
        self.assertDictEqual(sp.custom_names, {})
        self.assertIsNone(sp.custom_type)
        self.assertTrue(sp.is_array)
        self.assertFalse(sp.is_enum)
        self.assertFalse(sp.is_optional)
        self.assertFalse(sp.is_xml_attribute)
        self.assertFalse(sp.is_primitive_type())
        self.assertFalse(sp.is_helper_type())

    def test_datetime_using_helper(self) -> None:
        sp = ObjectMetadataLibrary.SerializableProperty(
            prop_name='publish_date', prop_type=datetime.datetime, custom_names={}, custom_type=Iso8601Date
        )
        self.assertEqual(sp.name, 'publish_date')
        self.assertEqual(sp.type_, datetime.datetime)
        self.assertEqual(sp.concrete_type, datetime.datetime)
        self.assertDictEqual(sp.custom_names, {})
        self.assertEqual(sp.custom_type, Iso8601Date)
        self.assertFalse(sp.is_array)
        self.assertFalse(sp.is_enum)
        self.assertFalse(sp.is_optional)
        self.assertFalse(sp.is_xml_attribute)
        self.assertFalse(sp.is_primitive_type())
        self.assertTrue(sp.is_helper_type())

    def test_string_native_list_primitive(self) -> None:
        sp = ObjectMetadataLibrary.SerializableProperty(
            prop_name='names', prop_type='list[str]', custom_names={}
        )
        self.assertEqual(sp.name, 'names')
        self.assertEqual(sp.type_, List[str])
        self.assertEqual(sp.concrete_type, str)
        self.assertTrue(sp.is_array)
        self.assertFalse(sp.is_enum)
        self.assertFalse(sp.is_optional)
        self.assertTrue(sp.is_primitive_type())

    def test_string_native_set_primitive(self) -> None:
        sp = ObjectMetadataLibrary.SerializableProperty(
            prop_name='names', prop_type='set[str]', custom_names={}
        )
        self.assertEqual(sp.name, 'names')
        self.assertEqual(sp.type_, Set[str])
        self.assertEqual(sp.concrete_type, str)
        self.assertTrue(sp.is_array)
        self.assertFalse(sp.is_enum)
        self.assertFalse(sp.is_optional)
        self.assertTrue(sp.is_primitive_type())

    def test_string_optional_native_list_primitive(self) -> None:
        sp = ObjectMetadataLibrary.SerializableProperty(
            prop_name='names', prop_type='Optional[list[str]]', custom_names={}
        )
        self.assertEqual(sp.name, 'names')
        self.assertEqual(sp.type_, List[str])
        self.assertEqual(sp.concrete_type, str)
        self.assertTrue(sp.is_array)
        self.assertFalse(sp.is_enum)
        self.assertTrue(sp.is_optional)
        self.assertTrue(sp.is_primitive_type())

    def test_string_native_set_model(self) -> None:
        sp = ObjectMetadataLibrary.SerializableProperty(
            prop_name='editions', prop_type="set['BookEdition']", custom_names={}
        )
        self.assertEqual(sp.name, 'editions')
        self.assertEqual(sp.type_, Set[BookEdition])
        self.assertEqual(sp.concrete_type, BookEdition)
        self.assertTrue(sp.is_array)
        self.assertFalse(sp.is_enum)
        self.assertFalse(sp.is_optional)
        self.assertFalse(sp.is_primitive_type())

    def test_string_optional_native_set_model(self) -> None:
        sp = ObjectMetadataLibrary.SerializableProperty(
            prop_name='editions', prop_type='Optional[set[BookEdition]]', custom_names={}
        )
        self.assertEqual(sp.name, 'editions')
        self.assertEqual(sp.type_, Set[BookEdition])
        self.assertEqual(sp.concrete_type, BookEdition)
        self.assertTrue(sp.is_array)
        self.assertFalse(sp.is_enum)
        self.assertTrue(sp.is_optional)
        self.assertFalse(sp.is_primitive_type())

    @skipIf(sys.version_info < (3, 9), 'PEP 585 native collection types require Python >= 3.9')
    def test_native_list_primitive(self) -> None:
        sp = ObjectMetadataLibrary.SerializableProperty(
            prop_name='names', prop_type=list[str], custom_names={}
        )
        self.assertEqual(sp.name, 'names')
        self.assertEqual(sp.type_, list[str])
        self.assertEqual(sp.concrete_type, str)
        self.assertTrue(sp.is_array)
        self.assertFalse(sp.is_enum)
        self.assertFalse(sp.is_optional)
        self.assertTrue(sp.is_primitive_type())

    @skipIf(sys.version_info < (3, 9), 'PEP 585 native collection types require Python >= 3.9')
    def test_native_set_primitive(self) -> None:
        sp = ObjectMetadataLibrary.SerializableProperty(
            prop_name='names', prop_type=set[str], custom_names={}
        )
        self.assertEqual(sp.name, 'names')
        self.assertEqual(sp.type_, set[str])
        self.assertEqual(sp.concrete_type, str)
        self.assertTrue(sp.is_array)
        self.assertFalse(sp.is_enum)
        self.assertFalse(sp.is_optional)
        self.assertTrue(sp.is_primitive_type())

    @skipIf(sys.version_info < (3, 9), 'PEP 585 native collection types require Python >= 3.9')
    def test_optional_native_list_primitive(self) -> None:
        sp = ObjectMetadataLibrary.SerializableProperty(
            prop_name='names', prop_type=Optional[list[str]], custom_names={}
        )
        self.assertEqual(sp.name, 'names')
        self.assertEqual(sp.type_, Optional[list[str]])
        self.assertEqual(sp.concrete_type, str)
        self.assertTrue(sp.is_array)
        self.assertFalse(sp.is_enum)
        self.assertTrue(sp.is_optional)
        self.assertTrue(sp.is_primitive_type())

    @skipIf(sys.version_info < (3, 9), 'PEP 585 native collection types require Python >= 3.9')
    def test_optional_native_set_model(self) -> None:
        sp = ObjectMetadataLibrary.SerializableProperty(
            prop_name='editions', prop_type=Optional[set[BookEdition]], custom_names={}
        )
        self.assertEqual(sp.name, 'editions')
        self.assertEqual(sp.type_, Optional[set[BookEdition]])
        self.assertEqual(sp.concrete_type, BookEdition)
        self.assertTrue(sp.is_array)
        self.assertFalse(sp.is_enum)
        self.assertTrue(sp.is_optional)
        self.assertFalse(sp.is_primitive_type())

    @skipIf(sys.version_info < (3, 9), 'PEP 585 native collection types require Python >= 3.9')
    def test_native_set_forward_ref_model(self) -> None:
        sp = ObjectMetadataLibrary.SerializableProperty(
            prop_name='editions', prop_type=set['BookEdition'], custom_names={}
        )
        self.assertEqual(sp.name, 'editions')
        self.assertEqual(sp.type_, Set[BookEdition])
        self.assertEqual(sp.concrete_type, BookEdition)
        self.assertTrue(sp.is_array)
        self.assertFalse(sp.is_enum)
        self.assertFalse(sp.is_optional)
        self.assertFalse(sp.is_primitive_type())

    @skipIf(sys.version_info < (3, 9), 'PEP 585 native collection types require Python >= 3.9')
    def test_optional_native_list_forward_ref_model(self) -> None:
        sp = ObjectMetadataLibrary.SerializableProperty(
            prop_name='editions', prop_type=Optional[list['BookEdition']], custom_names={}
        )
        self.assertEqual(sp.name, 'editions')
        self.assertEqual(sp.type_, List[BookEdition])
        self.assertEqual(sp.concrete_type, BookEdition)
        self.assertTrue(sp.is_array)
        self.assertFalse(sp.is_enum)
        self.assertTrue(sp.is_optional)
        self.assertFalse(sp.is_primitive_type())

    @skipIf(sys.version_info < (3, 9), 'PEP 585 native collection types require Python >= 3.9')
    def test_native_collections_roundtrip(self) -> None:
        @py_serializable.serializable_class
        class NativeShelf:

            def __init__(self, *, tags: Optional[set[str]] = None,
                         editions: Optional[list[BookEdition]] = None) -> None:
                self._tags = set(tags or ())
                self._editions = list(editions or ())

            @property
            @py_serializable.xml_array(XmlArraySerializationType.NESTED, 'tag')
            def tags(self) -> set[str]:
                return self._tags

            @property
            @py_serializable.xml_array(XmlArraySerializationType.FLAT, 'edition')
            def editions(self) -> list[BookEdition]:
                return self._editions

        shelf = NativeShelf(
            tags={'alpha'},
            editions=[BookEdition(number=1, name='First')],
        )
        loaded_json = NativeShelf.from_json(json.loads(shelf.as_json()))
        self.assertIsNotNone(loaded_json)
        assert loaded_json is not None
        self.assertEqual(set(loaded_json.tags), {'alpha'})
        self.assertEqual(loaded_json.editions, [BookEdition(number=1, name='First')])

        loaded_xml = NativeShelf.from_xml(StringIO(str(shelf.as_xml())))
        self.assertIsNotNone(loaded_xml)
        assert loaded_xml is not None
        self.assertEqual(set(loaded_xml.tags), {'alpha'})
        self.assertEqual(loaded_xml.editions, [BookEdition(number=1, name='First')])

    @skipIf(sys.version_info < (3, 9), 'PEP 585 native collection types require Python >= 3.9')
    def test_native_deferred_forward_ref_roundtrip(self) -> None:
        container = _DeferredNativeContainer(items=[_DeferredNativeItem(label='one')])
        loaded_json = _DeferredNativeContainer.from_json(json.loads(container.as_json()))
        self.assertIsNotNone(loaded_json)
        assert loaded_json is not None
        self.assertEqual(loaded_json.items, [_DeferredNativeItem(label='one')])
