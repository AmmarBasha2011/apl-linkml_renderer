"""مولّد تلقائياً — مكتبة linkml_renderer لـ APL.

مكتبة linkml_renderer للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية linkml_renderer، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

LINKML_RENDERER_FUNCS = {
    "لينكمل_رينديرير_باثس_كونتيكست_كونتيكست": "linkml_renderer.paths.context.Context",
    "لينكمل_رينديرير_باثس_كونتيكست_كونتيكست_ضبط_روت": "linkml_renderer.paths.context.Context.set_root",
    "لينكمل_رينديرير_باثس_كونتيكست_كونتيكست_فهرس_مدّد": "linkml_renderer.paths.context.Context.index_extend",
    "لينكمل_رينديرير_باثس_كونتيكست_كونتيكست_مدّد": "linkml_renderer.paths.context.Context.extend",
    "لينكمل_رينديرير_باثس_كونتيكست_مسار_كومبونينت": "linkml_renderer.paths.context.PathComponent",
    "لينكمل_رينديرير_باثس_كونتيكست_وبجيكت_مسار": "linkml_renderer.paths.context.ObjectPath",
    "لينكمل_رينديرير_باثس_كونتيكست_وبجيكت_مسار_ألحق": "linkml_renderer.paths.context.ObjectPath.append",
    "لينكمل_رينديرير_باثس_هتمل_كونتيكست_HTML_كونتيكست": "linkml_renderer.paths.html_context.HTMLContext",
    "لينكمل_رينديرير_رينديريرس_رينديرير_اتريبوت_بلوك": "linkml_renderer.renderers.renderer.AttributeBlock",
    "لينكمل_رينديرير_رينديريرس_رينديرير_رينديرير": "linkml_renderer.renderers.renderer.Renderer",
    "لينكمل_رينديرير_رينديريرس_رينديرير_رينديرير_اتريبوت_بلوكس": "linkml_renderer.renderers.renderer.Renderer.attribute_blocks",
    "لينكمل_رينديرير_رينديريرس_رينديرير_رينديرير_ريندير": "linkml_renderer.renderers.renderer.Renderer.render",
    "لينكمل_رينديرير_رينديريرس_رينديرير_رينديرير_سلوتس": "linkml_renderer.renderers.renderer.Renderer.slots",
    "لينكمل_رينديرير_رينديريرس_رينديرير_رينديرير_ورديريد_سلوتس": "linkml_renderer.renderers.renderer.Renderer.ordered_slots",
    "لينكمل_رينديرير_رينديريرس_ماركدون_رينديرير_ماركدون_رينديرير": "linkml_renderer.renderers.markdown_renderer.MarkdownRenderer",
    "لينكمل_رينديرير_رينديريرس_ماركدون_رينديرير_ماركدون_رينديرير_جينيرات": "linkml_renderer.renderers.markdown_renderer.MarkdownRenderer.generate",
    "لينكمل_رينديرير_رينديريرس_ماركدون_رينديرير_ماركدون_رينديرير_جينيرات_اتوم": "linkml_renderer.renderers.markdown_renderer.MarkdownRenderer.generate_atom",
    "لينكمل_رينديرير_رينديريرس_ماركدون_رينديرير_ماركدون_رينديرير_جينيرات_دوكومينت": "linkml_renderer.renderers.markdown_renderer.MarkdownRenderer.generate_document",
    "لينكمل_رينديرير_رينديريرس_ماركدون_رينديرير_ماركدون_رينديرير_جينيرات_ريفيرينك": "linkml_renderer.renderers.markdown_renderer.MarkdownRenderer.generate_reference",
    "لينكمل_رينديرير_رينديريرس_ماركدون_رينديرير_ماركدون_رينديرير_جينيرات_صف": "linkml_renderer.renderers.markdown_renderer.MarkdownRenderer.generate_tuple",
    "لينكمل_رينديرير_رينديريرس_ماركدون_رينديرير_ماركدون_رينديرير_جينيرات_وبجيكت": "linkml_renderer.renderers.markdown_renderer.MarkdownRenderer.generate_object",
    "لينكمل_رينديرير_رينديريرس_ماركدون_رينديرير_ماركدون_رينديرير_ريندير": "linkml_renderer.renderers.markdown_renderer.MarkdownRenderer.render",
    "لينكمل_رينديرير_رينديريرس_ماركدون_رينديرير_ماركدون_رينديرير_يليمينتس_إلى_تابل": "linkml_renderer.renderers.markdown_renderer.MarkdownRenderer.elements_to_table",
    "لينكمل_رينديرير_رينديريرس_ماركدون_رينديرير_ماركدون_رينديرير_يليمينتس_إلى_توبليس": "linkml_renderer.renderers.markdown_renderer.MarkdownRenderer.elements_to_tuples",
    "لينكمل_رينديرير_رينديريرس_ماركدون_رينديرير_ماركدون_رينديرير_يليمينتس_إلى_ديسكريبتيون_ليستس": "linkml_renderer.renderers.markdown_renderer.MarkdownRenderer.elements_to_description_lists",
    "لينكمل_رينديرير_رينديريرس_ماركدون_رينديرير_ماركدون_رينديرير_يليمينتس_إلى_ونورديريد_قائمة": "linkml_renderer.renderers.markdown_renderer.MarkdownRenderer.elements_to_unordered_list",
    "لينكمل_رينديرير_رينديريرس_ماركدون_رينديرير_ماركدون_كونتيكست": "linkml_renderer.renderers.markdown_renderer.MarkdownContext",
    "لينكمل_رينديرير_رينديريرس_ماركدون_رينديرير_ماركدون_وريتير": "linkml_renderer.renderers.markdown_renderer.MarkdownWriter",
    "لينكمل_رينديرير_رينديريرس_ماركدون_رينديرير_ماركدون_وريتير_بلوك": "linkml_renderer.renderers.markdown_renderer.MarkdownWriter.block",
    "لينكمل_رينديرير_رينديريرس_ماركدون_رينديرير_ماركدون_وريتير_تابل_رو": "linkml_renderer.renderers.markdown_renderer.MarkdownWriter.table_row",
    "لينكمل_رينديرير_رينديريرس_ماركدون_رينديرير_ماركدون_وريتير_تابل_هيدير": "linkml_renderer.renderers.markdown_renderer.MarkdownWriter.table_header",
    "لينكمل_رينديرير_رينديريرس_ماركدون_رينديرير_ماركدون_وريتير_سطر": "linkml_renderer.renderers.markdown_renderer.MarkdownWriter.line",
    "لينكمل_رينديرير_رينديريرس_ماركدون_رينديرير_ماركدون_وريتير_لينك": "linkml_renderer.renderers.markdown_renderer.MarkdownWriter.link",
    "لينكمل_رينديرير_رينديريرس_ماركدون_رينديرير_ماركدون_وريتير_ه": "linkml_renderer.renderers.markdown_renderer.MarkdownWriter.h",
    "لينكمل_رينديرير_رينديريرس_ماركدون_رينديرير_ماركدون_وريتير_ه_1": "linkml_renderer.renderers.markdown_renderer.MarkdownWriter.h1",
    "لينكمل_رينديرير_رينديريرس_ماركدون_رينديرير_ماركدون_وريتير_ه_2": "linkml_renderer.renderers.markdown_renderer.MarkdownWriter.h2",
    "لينكمل_رينديرير_رينديريرس_ماركدون_رينديرير_ماركدون_وريتير_ه_3": "linkml_renderer.renderers.markdown_renderer.MarkdownWriter.h3",
    "لينكمل_رينديرير_رينديريرس_ماركدون_رينديرير_ماركدون_وريتير_و": "linkml_renderer.renderers.markdown_renderer.MarkdownWriter.w",
    "لينكمل_رينديرير_رينديريرس_ميرميد_رينديرير_ميرميد_رينديرير": "linkml_renderer.renderers.mermaid_renderer.MermaidRenderer",
    "لينكمل_رينديرير_رينديريرس_ميرميد_رينديرير_ميرميد_رينديرير_جينيرات": "linkml_renderer.renderers.mermaid_renderer.MermaidRenderer.generate",
    "لينكمل_رينديرير_رينديريرس_ميرميد_رينديرير_ميرميد_رينديرير_جينيرات_دوكومينت": "linkml_renderer.renderers.mermaid_renderer.MermaidRenderer.generate_document",
    "لينكمل_رينديرير_رينديريرس_ميرميد_رينديرير_ميرميد_رينديرير_جينيرات_نود": "linkml_renderer.renderers.mermaid_renderer.MermaidRenderer.generate_node",
    "لينكمل_رينديرير_رينديريرس_ميرميد_رينديرير_ميرميد_رينديرير_ريندير": "linkml_renderer.renderers.mermaid_renderer.MermaidRenderer.render",
    "لينكمل_رينديرير_رينديريرس_ميرميد_رينديرير_ميرميد_كونتيكست": "linkml_renderer.renderers.mermaid_renderer.MermaidContext",
    "لينكمل_رينديرير_رينديريرس_ميرميد_رينديرير_ميرميد_وريتير": "linkml_renderer.renderers.mermaid_renderer.MermaidWriter",
    "لينكمل_رينديرير_رينديريرس_ميرميد_رينديرير_ميرميد_وريتير_سطر": "linkml_renderer.renderers.mermaid_renderer.MermaidWriter.line",
    "لينكمل_رينديرير_رينديريرس_ميرميد_رينديرير_ميرميد_وريتير_هيدير": "linkml_renderer.renderers.mermaid_renderer.MermaidWriter.header",
    "لينكمل_رينديرير_رينديريرس_ميرميد_رينديرير_ميرميد_وريتير_يدج": "linkml_renderer.renderers.mermaid_renderer.MermaidWriter.edge",
    "لينكمل_رينديرير_رينديريرس_ميرميد_رينديرير_ميرميد_وريتير_ينتيتي": "linkml_renderer.renderers.mermaid_renderer.MermaidWriter.entity",
    "لينكمل_رينديرير_رينديريرس_هتمل_رينديرير_HTML_رينديرير": "linkml_renderer.renderers.html_renderer.HTMLRenderer",
    "لينكمل_رينديرير_رينديريرس_هتمل_رينديرير_HTML_رينديرير_انتشور_يد": "linkml_renderer.renderers.html_renderer.HTMLRenderer.anchor_id",
    "لينكمل_رينديرير_رينديريرس_هتمل_رينديرير_HTML_رينديرير_جينيرات": "linkml_renderer.renderers.html_renderer.HTMLRenderer.generate",
    "لينكمل_رينديرير_رينديريرس_هتمل_رينديرير_HTML_رينديرير_جينيرات_اتوم": "linkml_renderer.renderers.html_renderer.HTMLRenderer.generate_atom",
    "لينكمل_رينديرير_رينديريرس_هتمل_رينديرير_HTML_رينديرير_جينيرات_دوكومينت": "linkml_renderer.renderers.html_renderer.HTMLRenderer.generate_document",
    "لينكمل_رينديرير_رينديريرس_هتمل_رينديرير_HTML_رينديرير_جينيرات_ريفيرينك": "linkml_renderer.renderers.html_renderer.HTMLRenderer.generate_reference",
    "لينكمل_رينديرير_رينديريرس_هتمل_رينديرير_HTML_رينديرير_جينيرات_صف": "linkml_renderer.renderers.html_renderer.HTMLRenderer.generate_tuple",
    "لينكمل_رينديرير_رينديريرس_هتمل_رينديرير_HTML_رينديرير_جينيرات_وبجيكت": "linkml_renderer.renderers.html_renderer.HTMLRenderer.generate_object",
    "لينكمل_رينديرير_رينديريرس_هتمل_رينديرير_HTML_رينديرير_ريندير": "linkml_renderer.renderers.html_renderer.HTMLRenderer.render",
    "لينكمل_رينديرير_رينديريرس_هتمل_رينديرير_HTML_رينديرير_يليمينتس_إلى_تابل": "linkml_renderer.renderers.html_renderer.HTMLRenderer.elements_to_table",
    "لينكمل_رينديرير_رينديريرس_هتمل_رينديرير_HTML_رينديرير_يليمينتس_إلى_توبليس": "linkml_renderer.renderers.html_renderer.HTMLRenderer.elements_to_tuples",
    "لينكمل_رينديرير_رينديريرس_هتمل_رينديرير_HTML_رينديرير_يليمينتس_إلى_ديسكريبتيون_ليستس": "linkml_renderer.renderers.html_renderer.HTMLRenderer.elements_to_description_lists",
    "لينكمل_رينديرير_رينديريرس_هتمل_رينديرير_HTML_رينديرير_يليمينتس_إلى_ونورديريد_قائمة": "linkml_renderer.renderers.html_renderer.HTMLRenderer.elements_to_unordered_list",
    "لينكمل_رينديرير_ستيل_ستيل_ينجين_ستيل_ينجين": "linkml_renderer.style.style_engine.StyleEngine",
    "لينكمل_رينديرير_ستيل_ستيل_ينجين_ستيل_ينجين_تيتل_سلوت": "linkml_renderer.style.style_engine.StyleEngine.title_slot",
    "لينكمل_رينديرير_ستيل_ستيل_ينجين_ستيل_ينجين_ديسكريبتيون_سلوت": "linkml_renderer.style.style_engine.StyleEngine.description_slot",
    "لينكمل_رينديرير_ستيل_ستيل_ينجين_ستيل_ينجين_سلوت_حسب_كوري": "linkml_renderer.style.style_engine.StyleEngine.slot_by_curie",
    "لينكمل_رينديرير_ستيل_ستيل_ينجين_ستيل_ينجين_سلوت_ريندير_اس": "linkml_renderer.style.style_engine.StyleEngine.slot_render_as",
    "لينكمل_رينديرير_ستيل_ستيل_ينجين_ستيل_ينجين_كونفيجور_سلوت": "linkml_renderer.style.style_engine.StyleEngine.configure_slot",
    "لينكمل_رينديرير_ستيل_ستيل_ينجين_ستيل_ينجين_كونفيجور_سلوتس": "linkml_renderer.style.style_engine.StyleEngine.configure_slots",
    "لينكمل_رينديرير_ستيل_موديل_HTML_فراميورك": "linkml_renderer.style.model.HTMLFramework",
    "لينكمل_رينديرير_ستيل_موديل_ريندير_رول": "linkml_renderer.style.model.RenderRule",
    "لينكمل_رينديرير_ستيل_موديل_ريندير_نوع": "linkml_renderer.style.model.RenderType",
    "لينكمل_رينديرير_ستيل_موديل_ريندير_يليمينت_نوع": "linkml_renderer.style.model.RenderElementType",
    "لينكمل_رينديرير_ستيل_موديل_سطر_ستيل": "linkml_renderer.style.model.LineStyle",
    "لينكمل_رينديرير_ستيل_موديل_شاب": "linkml_renderer.style.model.Shape",
    "لينكمل_رينديرير_ستيل_موديل_ضعيف_ريف_شيم_أساس_موديل": "linkml_renderer.style.model.WeakRefShimBaseModel",
    "لينكمل_رينديرير_ستيل_موديل_كونفيجوراتيون": "linkml_renderer.style.model.Configuration",
    "لينكمل_رينديرير_ستيل_موديل_كونفيجوريد_أساس_موديل": "linkml_renderer.style.model.ConfiguredBaseModel",
}

LINKML_RENDERER_CONSTS = {
    "لينكمل_رينديرير_رينديريرس_هتمل_رينديرير_بوتستراب_فيرسيون": "linkml_renderer.renderers.html_renderer.BOOTSTRAP_VERSION",
    "لينكمل_رينديرير_ستيل_موديل_ريندير_نوع_HTML": "linkml_renderer.style.model.RenderType.HTML",
    "لينكمل_رينديرير_ستيل_موديل_ريندير_نوع_ماركدون": "linkml_renderer.style.model.RenderType.MARKDOWN",
    "لينكمل_رينديرير_ستيل_موديل_ريندير_نوع_ميرميد": "linkml_renderer.style.model.RenderType.MERMAID",
    "لينكمل_رينديرير_ستيل_موديل_ريندير_يليمينت_نوع_NO_يليمينت": "linkml_renderer.style.model.RenderElementType.NO_ELEMENT",
    "لينكمل_رينديرير_ستيل_موديل_ريندير_يليمينت_نوع_TUPLE": "linkml_renderer.style.model.RenderElementType.TUPLE",
    "لينكمل_رينديرير_ستيل_موديل_سطر_ستيل_SOLID": "linkml_renderer.style.model.LineStyle.SOLID",
    "لينكمل_رينديرير_ستيل_موديل_سطر_ستيل_داشيد": "linkml_renderer.style.model.LineStyle.DASHED",
    "لينكمل_رينديرير_ستيل_موديل_سطر_ستيل_داوبل": "linkml_renderer.style.model.LineStyle.DOUBLE",
    "لينكمل_رينديرير_ستيل_موديل_سطر_ستيل_دوتيد": "linkml_renderer.style.model.LineStyle.DOTTED",
    "لينكمل_رينديرير_ستيل_موديل_شاب_دياموند": "linkml_renderer.style.model.Shape.DIAMOND",
    "لينكمل_رينديرير_ستيل_موديل_شاب_راونديد_سكوار": "linkml_renderer.style.model.Shape.ROUNDED_SQUARE",
    "لينكمل_رينديرير_ستيل_موديل_شاب_سكوار": "linkml_renderer.style.model.Shape.SQUARE",
    "لينكمل_رينديرير_ستيل_موديل_شاب_سيركل": "linkml_renderer.style.model.Shape.CIRCLE",
}

IMPORT_MODULES = ['linkml_renderer', 'linkml_renderer.paths.context', 'linkml_renderer.paths.html_context', 'linkml_renderer.renderers.html_renderer', 'linkml_renderer.renderers.markdown_renderer', 'linkml_renderer.renderers.mermaid_renderer', 'linkml_renderer.renderers.renderer', 'linkml_renderer.style.model', 'linkml_renderer.style.style_engine']
IMPORT_CHECK = r"(?<![\w.])(?:linkml_renderer)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

LINKML_RENDERER_HELP = [
    "# linkml_renderer - مكتبة linkml_renderer للغة APL",
]

_LINKML_RENDERER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _linkml_renderer_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in LINKML_RENDERER_CONSTS:
        return LINKML_RENDERER_CONSTS[word]
    if word in LINKML_RENDERER_FUNCS:
        return LINKML_RENDERER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def LINKML_RENDERER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _LINKML_RENDERER_TOKEN.sub(_linkml_renderer_replace, text)
