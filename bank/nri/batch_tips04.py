# nri tips 04 (30 Nov, 12:17 slot): tip reels as duo3d scenes. theme="tip". Facts only from topics.FACTS_NRI. Never promise a loan or subsidy.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, S, C, T, topics = _h.duo, _h.S, _h.C, _h.T, _h.topics
CTA_PRAVASI, CTA_NORKA = topics.CTA_PRAVASI, topics.CTA_NORKA

# tip: three questions that point a returnee to the right scheme (NDPREM, PMEGP, Mudra Tarun Plus)
duo("pvt005", "gulf_returnee", "B", "airport", "ഏത് സ്കീം\nനിങ്ങൾക്ക്?\n3 ചോദ്യം മതി", [
 ("V","wide","ഷമീറേ, നാട്ടിലെത്തി ബിസിനസ് തുടങ്ങുന്നവർ ഈ മൂന്ന് ചോദ്യം ആദ്യം ചോദിക്കണം."),
 ("V","V","ഒന്ന്: വിദേശത്ത് 2 വർഷമെങ്കിലും ജോലി ചെയ്ത് സ്ഥിരമായി വന്നതാണോ? എങ്കിൽ NORKA-യുടെ NDPREM നോക്കാം."),
 ("A","A","രണ്ട്: പുതിയ യൂണിറ്റാണോ? എങ്കിലേ PMEGP, അതായത് കേന്ദ്രത്തിന്റെ ലോൺ പ്ലസ് സബ്സിഡി പദ്ധതി."),
 ("V","V","മൂന്ന്: മുമ്പ് മുദ്ര തരുൺ ലോൺ എടുത്ത് തിരിച്ചടച്ചോ? എങ്കിലേ തരുൺ പ്ലസ്. എല്ലാറ്റിലും ലോൺ ബാങ്ക് തീരുമാനിക്കും."),
 ("A","wide","ഉത്തരം മൂന്ന്, വഴിയും തെളിയും.")],
 "പ്രവാസം? പുതിയ യൂണിറ്റ്?\nമുമ്പത്തെ ലോൺ?", CTA_NORKA, theme="tip",
 cap_ml="തിരിച്ചെത്തിയ പ്രവാസിക്ക് ഏത് സ്കീം? 1) വിദേശത്ത് 2+ വർഷം ജോലി ചെയ്ത് സ്ഥിരമായി വന്നതാണെങ്കിൽ NORKA NDPREM. 2) പുതിയ യൂണിറ്റാണെങ്കിൽ PMEGP (കേന്ദ്രത്തിന്റെ ലോൺ + സബ്സിഡി പദ്ധതി). 3) മുദ്ര തരുൺ ലോൺ തിരിച്ചടച്ചവർക്ക് തരുൺ പ്ലസ്. ലോൺ എല്ലാറ്റിലും ബാങ്ക് തീരുമാനിക്കും. നിങ്ങൾക്ക് ഏതാണ് ചേരുന്നത്?",
 cap_en="Which scheme fits a returnee? 1) Worked abroad 2+ years and back for good: NORKA NDPREM. 2) A new unit: PMEGP (the central loan-plus-subsidy scheme). 3) Repaid a Mudra Tarun loan: Tarun Plus. In every case the bank decides the loan. Which one fits you?",
 cap_mg="Thiricheththiya pravaasikku ethu scheme? 1) Videshathu 2+ varsham joli cheythu sthiramaayi vannathaanenkil NORKA NDPREM. 2) Puthiya unit aanenkil PMEGP (kendrathinte loan + subsidy padhathi). 3) Mudra Tarun loan thirichadachavarkku Tarun Plus. Loan ellaattilum bank theerumaanikkum. Ningalkku ethaanu cherunnathu?")

# tip (explainer): "What is FC-TRS?" existing shares change hands between a resident and a non-resident
duo("pvt006", "nri_investing", "B", "gulfoffice", "പുതിയ ഷെയർ അല്ല,\nപഴയ ഷെയർ വാങ്ങി.\nഫോം വേറെയാ!", [
 ("A","wide","ആസിഫേ, പുതിയ ഷെയർ കൊടുക്കുമ്പോൾ FC-GPR. പക്ഷേ ഉള്ള ഷെയർ ഒരാൾ വിറ്റാലോ?"),
 ("V","V","ഷഹാനാ, നാട്ടിലുള്ള ആളും വിദേശത്തുള്ള ആളും തമ്മിൽ ഷെയർ കൈമാറിയാൽ അതിന് FC-TRS."),
 ("A","A","അതെന്താ, എത്ര ദിവസത്തിനകം?"),
 ("V","V","ആ കൈമാറ്റം RBI-യെ അറിയിക്കുന്ന ഫോം. കൈമാറ്റം കഴിഞ്ഞ് 60 ദിവസത്തിനകം."),
 ("A","wide","പുതിയ ഷെയറിന് 30, കൈമാറ്റത്തിന് 60. രണ്ടും ഓർക്കുക.")],
 "FC-TRS: ഷെയർ കൈമാറ്റം,\n60 ദിവസത്തിനകം", CTA_PRAVASI, theme="tip",
 cap_ml="FC-TRS എന്താണ്? ഇന്ത്യയിൽ താമസിക്കുന്ന ആളും വിദേശത്ത് താമസിക്കുന്ന ആളും തമ്മിൽ ഉള്ള ഷെയർ കൈമാറിയാൽ RBI-യെ അറിയിക്കുന്ന FEMA ഫോം, കൈമാറ്റം കഴിഞ്ഞ് 60 ദിവസത്തിനകം. പുതിയ ഷെയർ കൊടുക്കുമ്പോൾ വേറെ ഫോം: FC-GPR, 30 ദിവസത്തിനകം. നിങ്ങളുടെ കമ്പനിയിൽ ഏതാണ് നടന്നത്?",
 cap_en="What is FC-TRS? The FEMA form that tells the RBI existing shares changed hands between a resident and a non-resident, within 60 days of the transfer. Issuing new shares uses a different form: FC-GPR, within 30 days. Which one happened in your company?",
 cap_mg="FC-TRS enthaanu? Indiayil thaamasikkunna aalum videshathu thaamasikkunna aalum thammil ulla share kaimaariyaal RBI-ye ariyikkunna FEMA form, kaimaattam kazhinju 60 divasathinakam. Puthiya share kodukkumpol vere form: FC-GPR, 30 divasathinakam. Ningalude company-il ethaanu nadannathu?")
