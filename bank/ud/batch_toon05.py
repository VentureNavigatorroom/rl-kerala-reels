# Toon batch 05 for ud (3 Dec), episode 10 of "ബിനുവിന്റെ വർക്ക്ഷോപ്പ്" (season 2): the buyer delays because no payment date was written.
# Facts only from topics.FACTS_UD. Never a fee, never promise a loan, subsidy, tender win or recovery.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "../_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
toon, S, C, T, topics = _h.toon, _h.S, _h.C, _h.T, _h.topics

toon("yx10", "service_unit", "B", {"A": "ബിനു", "B": "അപ്പൂപ്പൻ", "C": "സുരേഷ്"}, "8 വാൻ നന്നാക്കി.\nപണത്തിന്റെ തീയതി എഴുതിയില്ല", [
 ("C", "ബിനൂ, ഹോട്ടൽ മാനേജർ പറയുന്നു: തീയതി എഴുതിയിട്ടില്ലല്ലോ, സൗകര്യം പോലെ തരാം."),
 ("A", "അപ്പൂപ്പാ, എഴുതാത്തത് എന്റെ തെറ്റ്. ഇനി അവർക്ക് തോന്നുമ്പോൾ മതിയോ?"),
 ("B", "ഇല്ല മോനേ. ഉദ്യം ഉള്ള ചെറിയ യൂണിറ്റിന് കരാറില്ലെങ്കിൽ 15 ദിവസത്തിനുള്ളിൽ പണം കിട്ടണം."),
 ("C", "പതിനഞ്ചോ! നമ്മൾ മൂന്നാഴ്ച വെറുതെ ചിരിച്ചു നിന്നു.")],
 dict(title="ഇനി ഓരോ ഓർഡറിലും", rows=[("പണത്തിന്റെ ദിവസം", "എഴുതി വാങ്ങുക"), ("എഴുതുന്ന ദിവസം", "45 ദിവസത്തിനുള്ളിൽ"), ("ബിൽ തീയതി", "കലണ്ടറിൽ")], total=("ഒന്നും എഴുതിയില്ലെങ്കിൽ", "15 ദിവസം")),
 ["വാക്കാൽ ഉറപ്പിന് തീയതിയില്ല, നിയമത്തിന് ഉണ്ട്.", "ഓർമ്മപ്പെടുത്തൽ എപ്പോഴും എഴുതി, മര്യാദയോടെ."],
 "തീയതി എഴുതിയില്ലെങ്കിലും\nനിയമം എണ്ണുന്നുണ്ട്", topics.CTA_UDYAM, mentor="B", series="ബിനുവിന്റെ വർക്ക്ഷോപ്പ്", ep=10, next="ടേൺഓവർ കൂടി, ഇനിയും മൈക്രോയോ?", scene="shop", theme="faq",
 cap_ml="പണം തരേണ്ട തീയതി എഴുതിയില്ലെങ്കിൽ ബയർക്ക് തോന്നുമ്പോൾ തരാമെന്നല്ല. ഉദ്യം (സർക്കാരിന്റെ MSME രജിസ്ട്രേഷൻ) ഉള്ള മൈക്രോ, സ്മോൾ നിർമ്മാണ, സർവീസ് യൂണിറ്റിന് കരാറില്ലെങ്കിൽ 15 ദിവസത്തിനുള്ളിൽ, കരാറുണ്ടെങ്കിൽ പരമാവധി 45 ദിവസത്തിനുള്ളിൽ പണം കിട്ടണം. നിങ്ങളുടെ ഓർഡറിൽ പണത്തിന്റെ തീയതി ഉണ്ടോ?",
 cap_en="Binu serviced a hotel's eight vans and the manager said no payment date was written, so no hurry. For Udyam-registered (the government MSME registration) micro and small manufacturing and service units, the buyer must pay within 15 days when nothing is agreed, or within the agreed time of up to 45 days. Is the payment date on your orders?",
 cap_mg="Panam tharenda theeyathi ezhuthiyillenkil buyerkku thonnumpol tharaamennalla. Udyam ulla micro, small nirmmaana, service unitinu karaarillenkil 15 divasatthinullil, karaarundenkil paramaavadhi 45 divasatthinullil panam kittanam. Ningalude orderil panatthinte theeyathi undo?")
