from chift.openapi import openapi


def test_generic_enum_names_are_stable():
    # datamodel-codegen names inline enums Type, Type1, ... in the order it meets them,
    # so a new inline enum can steal an existing name on regeneration. Keep Type as the cube enum.
    assert {m.value for m in openapi.Type} == {"cube", "view"}
    assert {m.value for m in openapi.JournalRegulatoryTransmissionType} == {
        "e_invoicing",
        "tax_reporting",
    }
    assert "money" in {m.value for m in openapi.ObjectFieldType}
    assert not hasattr(openapi, "Type1")
    assert not hasattr(openapi, "Type2")
