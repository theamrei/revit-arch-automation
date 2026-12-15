# -*- coding: utf-8 -*-
"""Batch create architectural sheets with custom prefix and sequential numbering."""

from Autodesk.Revit.DB import (
    FilteredElementCollector,
    BuiltInCategory,
    ViewSheet,
    Transaction,
)
from pyrevit import revit, forms, script

doc = revit.doc


def get_existing_sheet_numbers():
    sheets = (
        FilteredElementCollector(doc)
        .OfClass(ViewSheet)
        .ToElements()
    )
    return set(s.SheetNumber for s in sheets)


def main():
    titleblocks = (
        FilteredElementCollector(doc)
        .OfCategory(BuiltInCategory.OST_TitleBlocks)
        .WhereElementIsElementType()
        .ToElements()
    )

    if not titleblocks:
        forms.alert("No Title Block families are loaded in this project.", exitscript=True)

    tb_dict = {
        "{} : {}".format(tb.FamilyName, tb.LookupParameter("Type Name").AsString()): tb
        for tb in titleblocks
    }

    selected_tb_name = forms.SelectFromList.show(
        sorted(tb_dict.keys()),
        title="Select Title Block",
        multiselect=False,
    )
    if not selected_tb_name:
        script.exit()

    prefix = forms.ask_for_string(default="A-", prompt="Sheet Number Prefix (e.g., A-):")
    if prefix is None:
        script.exit()

    start_str = forms.ask_for_string(default="101", prompt="Starting Number:")
    count_str = forms.ask_for_string(default="5", prompt="Number of Sheets to Create:")

    try:
        start_num = int(start_str)
        count = int(count_str)
        if count <= 0:
            raise ValueError
    except (ValueError, TypeError):
        forms.alert("Please enter valid positive integers.", exitscript=True)

    existing_numbers = get_existing_sheet_numbers()
    selected_tb = tb_dict[selected_tb_name]
    created_count = 0
    skipped = []

    t = Transaction(doc, "Batch Create Architectural Sheets")
    t.Start()
    try:
        for i in range(count):
            sheet_num = "{}{}".format(prefix, start_num + i)
            if sheet_num in existing_numbers:
                skipped.append(sheet_num)
                continue

            new_sheet = ViewSheet.Create(doc, selected_tb.Id)
            new_sheet.SheetNumber = sheet_num
            new_sheet.Name = "Architectural Sheet {}".format(start_num + i)
            created_count += 1
        t.Commit()
    except Exception as ex:
        t.RollBack()
        forms.alert("Error creating sheets:\n{}".format(ex), exitscript=True)

    msg = "Created {} sheet(s) successfully.".format(created_count)
    if skipped:
        msg += "\nSkipped existing numbers: {}".format(", ".join(skipped))

    forms.alert(msg, title="Batch Sheet Creator")


if __name__ == "__main__":
    main()
