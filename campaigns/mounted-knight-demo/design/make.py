"""Writes the whole campaign from `knight_numbers.py`: python3 design/make.py"""
import documents
import knight
import knight_numbers
import mail

files, lines = knight.write(ground=64)
documents.documents(knight_numbers, sorted(knight.WOUNDS), [mail.paint()])
print("%d functions, %d lines; wounds of %s" % (files, lines, sorted(knight.WOUNDS)))
