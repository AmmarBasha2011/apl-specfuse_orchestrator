"""مولّد تلقائياً — مكتبة specfuse_orchestrator لـ APL.

مكتبة specfuse للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية specfuse، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SPECFUSE_ORCHESTRATOR_FUNCS = {
    "سبيكفوس_ورتشيستراتور_باثس_حالة_روت": "specfuse.orchestrator.paths.state_root",
    "سبيكفوس_ورتشيستراتور_باثس_سوبسترات": "specfuse.orchestrator.paths.substrate",
    "سبيكفوس_ورتشيستراتور_بولير_اقرأ_يفينت_سجل": "specfuse.orchestrator.poller.read_event_log",
    "سبيكفوس_ورتشيستراتور_بولير_بارس_فرونتماتير": "specfuse.orchestrator.poller.parse_frontmatter",
    "سبيكفوس_ورتشيستراتور_بولير_بم_فيرسيون": "specfuse.orchestrator.poller.pm_version",
    "سبيكفوس_ورتشيستراتور_بولير_ترانسيتيون_ينيتياتيف": "specfuse.orchestrator.poller.transition_initiative",
    "سبيكفوس_ورتشيستراتور_بولير_جد_افتراضي_ريجيستري": "specfuse.orchestrator.poller.find_default_registry",
    "سبيكفوس_ورتشيستراتور_بولير_حدّث_ريجيستري_حالة": "specfuse.orchestrator.poller.update_registry_state",
    "سبيكفوس_ورتشيستراتور_بولير_حمّل_ينيتياتيف": "specfuse.orchestrator.poller.load_initiative",
    "سبيكفوس_ورتشيستراتور_بولير_ديسباتش_باكيند": "specfuse.orchestrator.poller.DispatchBackend",
    "سبيكفوس_ورتشيستراتور_بولير_ديسباتش_باكيند_ديسباتش": "specfuse.orchestrator.poller.DispatchBackend.dispatch",
    "سبيكفوس_ورتشيستراتور_بولير_رودماب_هيدينج_RE": "specfuse.orchestrator.poller.ROADMAP_HEADING_RE",
    "سبيكفوس_ورتشيستراتور_بولير_ستوب_ديسباتش": "specfuse.orchestrator.poller.StubDispatch",
    "سبيكفوس_ورتشيستراتور_بولير_ستوب_ديسباتش_ديسباتش": "specfuse.orchestrator.poller.StubDispatch.dispatch",
    "سبيكفوس_ورتشيستراتور_بولير_شغّل_باس": "specfuse.orchestrator.poller.run_pass",
    "سبيكفوس_ورتشيستراتور_بولير_ضبط_حالة_لابيل": "specfuse.orchestrator.poller.set_state_label",
    "سبيكفوس_ورتشيستراتور_بولير_غ_جسون": "specfuse.orchestrator.poller.gh_json",
    "سبيكفوس_ورتشيستراتور_بولير_فيتور": "specfuse.orchestrator.poller.Feature",
    "سبيكفوس_ورتشيستراتور_بولير_فيتور_اوتونومي": "specfuse.orchestrator.poller.feature_autonomy",
    "سبيكفوس_ورتشيستراتور_بولير_قائمة_فيتور_يسويس": "specfuse.orchestrator.poller.list_feature_issues",
    "سبيكفوس_ورتشيستراتور_بولير_كورينت_ينيتياتيف_حالة": "specfuse.orchestrator.poller.current_initiative_state",
    "سبيكفوس_ورتشيستراتور_بولير_لوب_ديسباتش": "specfuse.orchestrator.poller.LoopDispatch",
    "سبيكفوس_ورتشيستراتور_بولير_لوب_ديسباتش_ديسباتش": "specfuse.orchestrator.poller.LoopDispatch.dispatch",
    "سبيكفوس_ورتشيستراتور_بولير_لوب_كوماند": "specfuse.orchestrator.poller.loop_command",
    "سبيكفوس_ورتشيستراتور_بولير_مين": "specfuse.orchestrator.poller.main",
    "سبيكفوس_ورتشيستراتور_بولير_هل_دون": "specfuse.orchestrator.poller.is_done",
    "سبيكفوس_ورتشيستراتور_بولير_هيدرات_فروم_جيثوب": "specfuse.orchestrator.poller.hydrate_from_github",
    "سبيكفوس_ورتشيستراتور_بولير_يفينت_سكيليتون": "specfuse.orchestrator.poller.event_skeleton",
    "سبيكفوس_ورتشيستراتور_بولير_يكسيكوتور_فور": "specfuse.orchestrator.poller.executor_for",
    "سبيكفوس_ورتشيستراتور_بولير_يميت_يفينت": "specfuse.orchestrator.poller.emit_event",
    "سبيكفوس_ورتشيستراتور_بولير_ينيتياتيف": "specfuse.orchestrator.poller.Initiative",
    "سبيكفوس_ورتشيستراتور_تشيك_مانيفيست_مين": "specfuse.orchestrator.check_manifest.main",
    "سبيكفوس_ورتشيستراتور_رونير_أي_جات_اويتينج_ريفيو": "specfuse.orchestrator.runner.any_gate_awaiting_review",
    "سبيكفوس_ورتشيستراتور_رونير_ابروف_جات": "specfuse.orchestrator.runner.approve_gate",
    "سبيكفوس_ورتشيستراتور_رونير_بارس_فرونتماتير": "specfuse.orchestrator.runner.parse_frontmatter",
    "سبيكفوس_ورتشيستراتور_رونير_بلان_كومبليت": "specfuse.orchestrator.runner.plan_complete",
    "سبيكفوس_ورتشيستراتور_رونير_جد_ادوبتيد_دير": "specfuse.orchestrator.runner.find_adopted_dir",
    "سبيكفوس_ورتشيستراتور_رونير_جد_افتراضي_ريجيستري": "specfuse.orchestrator.runner.find_default_registry",
    "سبيكفوس_ورتشيستراتور_رونير_جد_فيتور_برانتش": "specfuse.orchestrator.runner.find_feature_branch",
    "سبيكفوس_ورتشيستراتور_رونير_ريبو_تشيكاوت": "specfuse.orchestrator.runner.repo_checkout",
    "سبيكفوس_ورتشيستراتور_رونير_شغّل_بولير": "specfuse.orchestrator.runner.run_poller",
    "سبيكفوس_ورتشيستراتور_رونير_شغّل_لوب": "specfuse.orchestrator.runner.run_loop",
    "سبيكفوس_ورتشيستراتور_رونير_ضبط_فرونتماتير_فيلد": "specfuse.orchestrator.runner.set_frontmatter_field",
    "سبيكفوس_ورتشيستراتور_رونير_فيتور_وركتري": "specfuse.orchestrator.runner.feature_worktree",
    "سبيكفوس_ورتشيستراتور_رونير_كل_جاتيس_باسيد": "specfuse.orchestrator.runner.all_gates_passed",
    "سبيكفوس_ورتشيستراتور_رونير_مين": "specfuse.orchestrator.runner.main",
    "سبيكفوس_ورتشيستراتور_رونير_يميت_سوماري": "specfuse.orchestrator.runner.emit_summary",
    "سبيكفوس_ورتشيستراتور_رونير_ينكود_يد": "specfuse.orchestrator.runner.encode_id",
    "سبيكفوس_ورتشيستراتور_ريس_سبيك_يسوي_سيكتيون_نص": "specfuse.orchestrator.raise_spec_issue.section_text",
    "سبيكفوس_ورتشيستراتور_ريس_سبيك_يسوي_مين": "specfuse.orchestrator.raise_spec_issue.main",
    "سبيكفوس_ورتشيستراتور_ريكونسيل_وفيريديس_ريكونسيل": "specfuse.orchestrator.reconcile_overrides.reconcile",
    "سبيكفوس_ورتشيستراتور_ريكونسيل_وفيريديس_مين": "specfuse.orchestrator.reconcile_overrides.main",
    "سبيكفوس_ورتشيستراتور_ريكونسيل_وفيريديس_يسوي_حالة": "specfuse.orchestrator.reconcile_overrides.issue_state",
    "سبيكفوس_ورتشيستراتور_ريكونسيل_وفيريديس_يميت_يفينت": "specfuse.orchestrator.reconcile_overrides.emit_event",
    "سبيكفوس_ورتشيستراتور_سبيك_يسوي_ديسباتشير_افتح_سبيك_يسويس": "specfuse.orchestrator.spec_issue_dispatcher.open_spec_issues",
    "سبيكفوس_ورتشيستراتور_سبيك_يسوي_ديسباتشير_ديسباتش_واحد": "specfuse.orchestrator.spec_issue_dispatcher.dispatch_one",
    "سبيكفوس_ورتشيستراتور_سبيك_يسوي_ديسباتشير_شغّل_باس": "specfuse.orchestrator.spec_issue_dispatcher.run_pass",
    "سبيكفوس_ورتشيستراتور_سبيك_يسوي_ديسباتشير_مين": "specfuse.orchestrator.spec_issue_dispatcher.main",
    "سبيكفوس_ورتشيستراتور_فاليدات_فرونتماتير_اقرأ_كونتينت_فروم_ستدين": "specfuse.orchestrator.validate_frontmatter.read_content_from_stdin",
    "سبيكفوس_ورتشيستراتور_فاليدات_فرونتماتير_اقرأ_كونتينت_فروم_ملف": "specfuse.orchestrator.validate_frontmatter.read_content_from_file",
    "سبيكفوس_ورتشيستراتور_فاليدات_فرونتماتير_تراك_فيندينجس": "specfuse.orchestrator.validate_frontmatter.track_findings",
    "سبيكفوس_ورتشيستراتور_فاليدات_فرونتماتير_تشيك": "specfuse.orchestrator.validate_frontmatter.check",
    "سبيكفوس_ورتشيستراتور_فاليدات_فرونتماتير_ثيم_فيندينجس": "specfuse.orchestrator.validate_frontmatter.theme_findings",
    "سبيكفوس_ورتشيستراتور_فاليدات_فرونتماتير_حمّل_فاليداتور": "specfuse.orchestrator.validate_frontmatter.load_validator",
    "سبيكفوس_ورتشيستراتور_فاليدات_فرونتماتير_ديكلاريد_تراكس": "specfuse.orchestrator.validate_frontmatter.declared_tracks",
    "سبيكفوس_ورتشيستراتور_فاليدات_فرونتماتير_ديكلاريد_ثيميس": "specfuse.orchestrator.validate_frontmatter.declared_themes",
    "سبيكفوس_ورتشيستراتور_فاليدات_فرونتماتير_فاليدات": "specfuse.orchestrator.validate_frontmatter.validate",
    "سبيكفوس_ورتشيستراتور_فاليدات_فرونتماتير_ميمبيرشيب_فيندينجس": "specfuse.orchestrator.validate_frontmatter.membership_findings",
    "سبيكفوس_ورتشيستراتور_فاليدات_فرونتماتير_مين": "specfuse.orchestrator.validate_frontmatter.main",
    "سبيكفوس_ورتشيستراتور_فاليدات_فرونتماتير_يرورس_فور": "specfuse.orchestrator.validate_frontmatter.errors_for",
    "سبيكفوس_ورتشيستراتور_فاليدات_فرونتماتير_يكستراكت_فرونتماتير": "specfuse.orchestrator.validate_frontmatter.extract_frontmatter",
    "سبيكفوس_ورتشيستراتور_فاليدات_يفينت_تكرار_أسطر_فروم_ستدين": "specfuse.orchestrator.validate_event.iter_lines_from_stdin",
    "سبيكفوس_ورتشيستراتور_فاليدات_يفينت_تكرار_أسطر_فروم_ملف": "specfuse.orchestrator.validate_event.iter_lines_from_file",
    "سبيكفوس_ورتشيستراتور_فاليدات_يفينت_حمّل_بير_نوع_فاليداتور": "specfuse.orchestrator.validate_event.load_per_type_validator",
    "سبيكفوس_ورتشيستراتور_فاليدات_يفينت_حمّل_فاليداتور": "specfuse.orchestrator.validate_event.load_validator",
    "سبيكفوس_ورتشيستراتور_فاليدات_يفينت_فاليدات": "specfuse.orchestrator.validate_event.validate",
    "سبيكفوس_ورتشيستراتور_فاليدات_يفينت_فاليدات_سطر": "specfuse.orchestrator.validate_event.validate_line",
    "سبيكفوس_ورتشيستراتور_فاليدات_يفينت_فورمات_خطأ": "specfuse.orchestrator.validate_event.format_error",
    "سبيكفوس_ورتشيستراتور_فاليدات_يفينت_مين": "specfuse.orchestrator.validate_event.main",
    "سبيكفوس_ورتشيستراتور_قا_ديسباتشير_افتراضي_ريجيستري": "specfuse.orchestrator.qa_dispatcher.default_registry",
    "سبيكفوس_ورتشيستراتور_قا_ديسباتشير_ديسباتش_واحد": "specfuse.orchestrator.qa_dispatcher.dispatch_one",
    "سبيكفوس_ورتشيستراتور_قا_ديسباتشير_ريدي_قا_يسويس": "specfuse.orchestrator.qa_dispatcher.ready_qa_issues",
    "سبيكفوس_ورتشيستراتور_قا_ديسباتشير_شغّل_باس": "specfuse.orchestrator.qa_dispatcher.run_pass",
    "سبيكفوس_ورتشيستراتور_قا_ديسباتشير_مين": "specfuse.orchestrator.qa_dispatcher.main",
    "سبيكفوس_ورتشيستراتور_قا_ديسباتشير_ينفولفيد_ريبوس": "specfuse.orchestrator.qa_dispatcher.involved_repos",
    "سبيكفوس_ورتشيستراتور_كلي_بروفيسيون_سوبسترات": "specfuse.orchestrator.cli.provision_substrate",
    "سبيكفوس_ورتشيستراتور_كلي_بويلد_بارسير": "specfuse.orchestrator.cli.build_parser",
    "سبيكفوس_ورتشيستراتور_كلي_سيلف_بروفيسيون_يف_ستال": "specfuse.orchestrator.cli.self_provision_if_stale",
    "سبيكفوس_ورتشيستراتور_كلي_مين": "specfuse.orchestrator.cli.main",
    "سبيكفوس_ورتشيستراتور_ونيرشيب_فراجمينت": "specfuse.orchestrator.ownership_fragment",
    "سبيكفوس_ورتشيستراتور_ينيت_انسخ_تري": "specfuse.orchestrator.init.copy_tree",
    "سبيكفوس_ورتشيستراتور_ينيت_انسخ_ملف": "specfuse.orchestrator.init.copy_file",
    "سبيكفوس_ورتشيستراتور_ينيت_تزامن_لابيلس": "specfuse.orchestrator.init.sync_labels",
    "سبيكفوس_ورتشيستراتور_ينيت_جيتيجنور_جوارد": "specfuse.orchestrator.init.gitignore_guard",
    "سبيكفوس_ورتشيستراتور_ينيت_ديسكوفير_ريبوس": "specfuse.orchestrator.init.discover_repos",
    "سبيكفوس_ورتشيستراتور_ينيت_ريبو_سلوج": "specfuse.orchestrator.init.repo_slug",
    "سبيكفوس_ورتشيستراتور_ينيت_سجل": "specfuse.orchestrator.init.log",
    "سبيكفوس_ورتشيستراتور_ينيت_شغّل_لوب_ينيت": "specfuse.orchestrator.init.run_loop_init",
    "سبيكفوس_ورتشيستراتور_ينيت_مين": "specfuse.orchestrator.init.main",
    "سبيكفوس_ورتشيستراتور_ينيت_وير_كلاود": "specfuse.orchestrator.init.wire_claude",
    "سبيكفوس_ورتشيستراتور_ينيت_ينستال_ريكورد": "specfuse.orchestrator.init.InstallRecord",
    "سبيكفوس_ورتشيستراتور_ينيت_ينستال_ريكورد_ساف": "specfuse.orchestrator.init.InstallRecord.save",
    "سبيكفوس_ورتشيستراتور_ينيت_ينستال_ريكورد_لوكالي_موديفيد": "specfuse.orchestrator.init.InstallRecord.locally_modified",
    "سبيكفوس_ورتشيستراتور_ينيت_ينستال_ريكورد_نوت": "specfuse.orchestrator.init.InstallRecord.note",
    "سبيكفوس_ورتشيستراتور_ينيت_ينستال_ينتري": "specfuse.orchestrator.init.install_entry",
    "سبيكفوس_ورتشيستراتور_ينيت_ينستال_ينتو": "specfuse.orchestrator.init.install_into",
    "سبيكفوس_ورتشيستراتور_ينيت_ينسور_جيتيجنور": "specfuse.orchestrator.init.ensure_gitignore",
}

SPECFUSE_ORCHESTRATOR_CONSTS = {
    "سبيكفوس_ورتشيستراتور_بولير_LOOP_ميسينج_HINT": "specfuse.orchestrator.poller.LOOP_MISSING_HINT",
    "سبيكفوس_ورتشيستراتور_ريس_سبيك_يسوي_LABEL_ينيتياتيف_COLOR": "specfuse.orchestrator.raise_spec_issue.LABEL_INITIATIVE_COLOR",
    "سبيكفوس_ورتشيستراتور_ريس_سبيك_يسوي_افتراضي_SPECS_REPO": "specfuse.orchestrator.raise_spec_issue.DEFAULT_SPECS_REPO",
    "سبيكفوس_ورتشيستراتور_سبيك_يسوي_ديسباتشير_BUSY_LABEL": "specfuse.orchestrator.spec_issue_dispatcher.BUSY_LABEL",
    "سبيكفوس_ورتشيستراتور_سبيك_يسوي_ديسباتشير_SPEC_LABEL": "specfuse.orchestrator.spec_issue_dispatcher.SPEC_LABEL",
    "سبيكفوس_ورتشيستراتور_سبيك_يسوي_ديسباتشير_افتراضي_SLUG": "specfuse.orchestrator.spec_issue_dispatcher.DEFAULT_SLUG",
    "سبيكفوس_ورتشيستراتور_سبيك_يسوي_ديسباتشير_ترياج_SKILL": "specfuse.orchestrator.spec_issue_dispatcher.TRIAGE_SKILL",
    "سبيكفوس_ورتشيستراتور_فاليدات_فرونتماتير_MINT_ستشيما_FILE": "specfuse.orchestrator.validate_frontmatter.MINT_SCHEMA_FILE",
    "سبيكفوس_ورتشيستراتور_فاليدات_فرونتماتير_تراكس_FILE": "specfuse.orchestrator.validate_frontmatter.TRACKS_FILE",
    "سبيكفوس_ورتشيستراتور_فاليدات_فرونتماتير_ثيميس_FILE": "specfuse.orchestrator.validate_frontmatter.THEMES_FILE",
    "سبيكفوس_ورتشيستراتور_قا_ديسباتشير_QA_LABEL": "specfuse.orchestrator.qa_dispatcher.QA_LABEL",
    "سبيكفوس_ورتشيستراتور_قا_ديسباتشير_QA_كلاود": "specfuse.orchestrator.qa_dispatcher.QA_CLAUDE",
    "سبيكفوس_ورتشيستراتور_كلي_رودماب_SEED": "specfuse.orchestrator.cli.ROADMAP_SEED",
    "سبيكفوس_ورتشيستراتور_يدس_ROOT_ID": "specfuse.orchestrator.ids.ROOT_ID",
    "سبيكفوس_ورتشيستراتور_يدس_فيتور_ID": "specfuse.orchestrator.ids.FEATURE_ID",
    "سبيكفوس_ورتشيستراتور_يدس_ينيتياتيف_ID": "specfuse.orchestrator.ids.INITIATIVE_ID",
    "سبيكفوس_ورتشيستراتور_ينيت_جيتيجنور_هيدير": "specfuse.orchestrator.init.GITIGNORE_HEADER",
    "سبيكفوس_ورتشيستراتور_ينيت_ماركير": "specfuse.orchestrator.init.MARKER",
    "سبيكفوس_ورتشيستراتور_ينيت_ينستال_ريكورد_2": "specfuse.orchestrator.init.INSTALL_RECORD",
}

IMPORT_MODULES = ['specfuse', 'specfuse.orchestrator', 'specfuse.orchestrator.check_manifest', 'specfuse.orchestrator.cli', 'specfuse.orchestrator.ids', 'specfuse.orchestrator.init', 'specfuse.orchestrator.paths', 'specfuse.orchestrator.poller', 'specfuse.orchestrator.qa_dispatcher', 'specfuse.orchestrator.raise_spec_issue', 'specfuse.orchestrator.reconcile_overrides', 'specfuse.orchestrator.runner', 'specfuse.orchestrator.spec_issue_dispatcher', 'specfuse.orchestrator.validate_event', 'specfuse.orchestrator.validate_frontmatter']
IMPORT_CHECK = r"(?<![\w.])(?:specfuse)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SPECFUSE_ORCHESTRATOR_HELP = [
    "# specfuse_orchestrator - مكتبة specfuse للغة APL",
]

_SPECFUSE_ORCHESTRATOR_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _specfuse_orchestrator_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SPECFUSE_ORCHESTRATOR_CONSTS:
        return SPECFUSE_ORCHESTRATOR_CONSTS[word]
    if word in SPECFUSE_ORCHESTRATOR_FUNCS:
        return SPECFUSE_ORCHESTRATOR_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SPECFUSE_ORCHESTRATOR_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SPECFUSE_ORCHESTRATOR_TOKEN.sub(_specfuse_orchestrator_replace, text)
