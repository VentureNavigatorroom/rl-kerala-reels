# val: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('qvd116', 'esop_plan', 'A', 'library', 'ഇസോപ്പ് നൽകുമ്പോൾ കമ്പനി വാല്യുവേഷൻ\nആവശ്യമുണ്ടോ?', [('A', 'wide', 'അനൂപേ, ജീവനക്കാർക്ക് ഇസോപ്പ് നൽകാൻ തീരുമാനിച്ചു.'), ('V', 'V', 'ഗ്രീഷ്മേ, അതിന് വാല്യുവേഷൻ നിർബന്ധമാണോ?'), ('A', 'A', 'ആദ്യം ഫെയർ വാല്യു കണ്ടെത്തേണ്ടതുണ്ട്.'), ('V', 'wide', 'അംഗീകൃത രീതിയിൽ സർട്ടിഫിക്കറ്റ് വേണം.')],
 'ഇസോപ്പ് പ്ലാൻ\nശരിയായ രേഖകൾ', topics.CTAS['val'][0], theme='faq',
 cap_ml='ജീവനക്കാർക്ക് ഇസോപ്പ് നൽകുമ്പോൾ വാല്യുവേഷൻ എന്തിനാണ് വേണ്ടത് എന്ന് അറിയാമോ? സുഹൃത്തുക്കൾക്ക് ഷെയർ ചെയ്യൂ.',
 cap_en='Why company valuation is needed when issuing ESOPs to employees.',
 cap_mg='Jeevanakkarkku ESOP nalkumbol valuation enthinanu vendathu ennariyamo? Koottukarkku share cheyyoo.')

duo('qvd117', 'partner_exit', 'B', 'rooftop', 'പാർട്ണർ പോകുമ്പോൾ ഷെയർ മൂല്യം എങ്ങനെ\nകാണും?', [('A', 'wide', 'ശ്യാമേ, കമ്പനിയിൽ നിന്ന് ഒരു പങ്കാളി പുറത്തുപോകുന്നു.'), ('V', 'V', 'ആര്യേ, അപ്പോൾ ഷെയറിന്റെ മൂല്യം എങ്ങനെ തിട്ടപ്പെടുത്തും?'), ('A', 'A', 'വാല്യുവേഷൻ റിപ്പോർട്ട് ഇവിടെ ആവശ്യമാണ്.'), ('V', 'wide', 'കൃത്യമായ കണക്കുകൾ തർക്കങ്ങൾ ഒഴിവാക്കും.')],
 'പങ്കാളി മാറുമ്പോൾ\nമൂല്യം നിർണയിക്കുക', topics.CTAS['val'][0], theme='crm',
 cap_ml='പാർട്ണർ കമ്പനി വിട്ടുപോകുമ്പോൾ വാല്യുവേഷൻ എങ്ങനെ ബാധിക്കുന്നു എന്ന് അറിയൂ.',
 cap_en='Understand valuation requirements when a partner exits the company.',
 cap_mg='Partner kompani vittupokumbol valuation engane badhikkunnu ennu ariyoo.')
