from __future__ import annotations
from dataclasses import KW_ONLY, field
import typing as t
import rio
from ... import components as comps
from ... import lu
lang = 1

@rio.page(
    name="ThanksPage",
    url_segment="thanks-page",
)
class ThanksPage(rio.Component):
    """
    A sample page, containing recent news articles about the company.
    """

    def build(self) -> rio.Component:
        return rio.Column(
            rio.Text("Recent Thanks", style="heading1"),
            rio.Text(lu.sign_up[lang],
            ),
            spacing=2,
            min_width=60,
            margin_bottom=4,
            align_x=0.5,
            align_y=0,
        )

