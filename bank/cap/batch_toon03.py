# cap toon 03 (3 Dec, 19:17 slot): series "ഫാത്തിമയുടെ ഷെയർ കണക്ക്", eps 7-8, short-reel rule (hook <=7 words, 4 lines). Facts only from topics.FACTS_CAP. Never a company value; never promise funding.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
toon, S, C, T, topics = _h.toon, _h.S, _h.C, _h.T, _h.topics
CTA_CAPTABLE, CTA_SHARES = topics.CTA_CAPTABLE, topics.CTA_SHARES
SER = "ഫാത്തിമയുടെ ഷെയർ കണക്ക്"

toon("ctx07", "demat_due", "A", {"A": "ഫാത്തിമ", "B": "അമ്മാവൻ"}, "പുതിയ റൗണ്ട് റെഡി.\nഷെയർ ഇപ്പോഴും പേപ്പറിൽ", [
 ("A", "അമ്മാവാ, ഇൻവെസ്റ്റർ റെഡി. നമ്മുടെ ഷെയർ ഇപ്പോഴും പേപ്പർ സർട്ടിഫിക്കറ്റിലാണ്."),
 ("B", "ആദ്യ ചോദ്യം: കമ്പനി ഇപ്പോഴും സ്മോൾ കമ്പനിയാണോ? ആണെങ്കിൽ ഡീമാറ്റ് ഇളവുണ്ട്."),
 ("A", "ഈ വർഷം നന്നായി വളർന്നു. ഇനി സ്മോൾ അല്ലെന്ന് തോന്നുന്നു."),
 ("B", "എങ്കിൽ പുതിയ ഷെയർ ഇറക്കും മുമ്പ് നിന്റെയും ഡയറക്ടർമാരുടെയും ഷെയർ ഡീമാറ്റിലാക്കണം.")],
 dict(title="റൗണ്ടിന് മുമ്പ് ഡീമാറ്റ്", rows=[("സ്മോൾ കമ്പനി", "ഇളവുണ്ട്"), ("അല്ലെങ്കിൽ", "ഡീമാറ്റിൽ മാത്രം ഇറക്കൽ"), ("പ്രൊമോട്ടർ, ഡയറക്ടർ ഷെയർ", "ആദ്യം ഡീമാറ്റ്")], total=("ആദ്യ ചോദ്യം", "നമ്മൾ ഏത് തരം?")),
 ["കമ്പനി വളരുമ്പോൾ നിയമവും മാറും.", "ഇൻവെസ്റ്റർ കാത്തുനിൽക്കും മുമ്പ് ഡീമാറ്റ് തീർക്കുക."],
 "റൗണ്ടിന് മുമ്പ്\nഡീമാറ്റ് നോക്കുക", CTA_SHARES, mentor="B", series=SER, ep=7, next="റൗണ്ട് കഴിഞ്ഞു. ഷീറ്റ് പഴയത്!", scene="office", theme="faq",
 cap_ml="പുതിയ റൗണ്ടിന് മുമ്പ് ആദ്യം നോക്കേണ്ടത്: കമ്പനി ഇപ്പോഴും സ്മോൾ കമ്പനിയാണോ? അല്ലെങ്കിൽ MCA നിയമപ്രകാരം (Rule 9B) ഷെയർ ഇറക്കലും കൈമാറ്റവും ഡീമാറ്റിൽ (ഷെയർ ഇലക്ട്രോണിക് ആയി സൂക്ഷിക്കൽ) മാത്രം, പ്രൊമോട്ടർമാരുടെയും ഡയറക്ടർമാരുടെയും ഷെയർ ആദ്യം ഡീമാറ്റിലാക്കണം. നിങ്ങളുടെ ഷെയർ പേപ്പറിലോ ഡീമാറ്റിലോ?",
 cap_en="Fathima's shares are still on paper and a round is ready. First question: is the company still a small company? If not, MCA Rule 9B says shares must be issued and transferred only in demat (electronic) form, and promoters' and directors' holdings must be in demat before a new issue. Paper or demat?",
 cap_mg="Puthiya roundinu munpu aadyam nokkendathu: company ippozhum small company aano? Allenkil MCA niyamaprakaaram share irakkalum kaimaattavum demat-il maathram, promotermaarudeyum directormaarudeyum share aadyam demat-ilaakkanam. Ningalude share paperilo demat-ilo?")

toon("ctx08", "messy_shares", "B", {"A": "ഫാത്തിമ", "B": "അമ്മാവൻ", "C": "ഷഹീൻ"}, "\"റൗണ്ട് കഴിഞ്ഞു.\nഷീറ്റ് പിന്നെ ശരിയാക്കാം\"", [
 ("C", "ഫാത്തിമാ, റൗണ്ട് കഴിഞ്ഞല്ലോ. ക്യാപ് ടേബിൾ അടുത്ത മാസം ശരിയാക്കിയാൽ പോരേ?"),
 ("A", "അമ്മാവാ, അത് മതിയോ?"),
 ("B", "പോരാ. അലോട്ട് ചെയ്ത ദിവസം തന്നെ ഷീറ്റും രജിസ്റ്റർ ഓഫ് മെമ്പേഴ്സും പുതുക്കണം."),
 ("C", "പിന്നെ ആർഒസിക്ക് പാസ്-3. മൂന്നിലും ഒരേ എണ്ണം വരണം, അല്ലേ?")],
 dict(title="അലോട്ട്മെന്റ് ദിവസം", rows=[("ക്യാപ് ടേബിൾ", "പുതുക്കുക"), ("രജിസ്റ്റർ ഓഫ് മെമ്പേഴ്സ്", "പുതുക്കുക"), ("ആർഒസി", "പാസ്-3 ഫയൽ")], total=("മൂന്നിലും", "ഒരേ എണ്ണം")),
 ["പിന്നെ ചെയ്യാം എന്നത് അടുത്ത റൗണ്ടിലെ റെഡ് ഫ്ലാഗ്.", "ഷെയർ ഇറങ്ങിയ ദിവസം കണക്കും ഇറങ്ങണം."],
 "ഷെയർ ഇറങ്ങിയ ദിവസം\nകണക്കും പുതുക്കുക", CTA_CAPTABLE, mentor="B", series=SER, ep=8, next="ഉപദേശകന് ഷെയർ വാക്ക്: എഴുതിയോ?", scene="office", theme="new",
 cap_ml="റൗണ്ട് കഴിഞ്ഞ് ക്യാപ് ടേബിൾ \"പിന്നെ\" ശരിയാക്കിയാൽ അടുത്ത ഇൻവെസ്റ്റർ കാണുന്നത് മൂന്ന് വ്യത്യസ്ത എണ്ണം. അലോട്ട്മെന്റ് (പുതിയ ഷെയർ കൊടുക്കൽ) നടന്ന ദിവസം ക്യാപ് ടേബിളും രജിസ്റ്റർ ഓഫ് മെമ്പേഴ്സും (കമ്പനിയുടെ ഷെയർഹോൾഡർ പട്ടിക) പുതുക്കുക, ROC-യിൽ PAS-3 (ഷെയർ കൊടുത്തത് അറിയിക്കുന്ന ഫോം) ഫയൽ ചെയ്യുക. നിങ്ങളുടെ മൂന്നും ഒത്തുപോകുന്നുണ്ടോ?",
 cap_en="Shaheen wanted to fix the cap table 'next month' after the round. On allotment day, update the cap table and the register of members (the company's shareholder list), and file PAS-3 (the return of allotment) with the ROC. Do your three records match?",
 cap_mg="Round kazhinju cap table 'pinne' shariyaakkiyaal aduttha investor kaanunnathu moonnu vyathyastha ennam. Allotment nadanna divasam cap tableum register of membersum puthukkuka, ROC-yil PAS-3 file cheyyuka. Ningalude moonnum otthupokunnundo?")
