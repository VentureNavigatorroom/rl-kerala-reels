# Toon batch 05 for fp (3 Dec), episode 10 of "കിരണിന്റെ ഫണ്ടിംഗ് യാത്ര" (season 2): the month the cash runs out moved, and nobody updated the sheet.
# Facts only from topics.FACTS_FP. No fees.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "../_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
toon, S, C, T, topics = _h.toon, _h.S, _h.C, _h.T, _h.topics

toon("fpx10", "early_revenue", "B", {"A": "കിരൺ", "B": "അമ്മൂമ്മ", "C": "അനഘ"}, "ഷീറ്റ് പറഞ്ഞു: പണം\n12 മാസം. ബാങ്ക് പറഞ്ഞു:\n7 മാസം", [
 ("C", "കിരണേ, ബാങ്ക് സ്റ്റേറ്റ്മെന്റ് നോക്കി. ഈ പോക്ക് പോയാൽ ഏഴാം മാസം ശമ്പളം കൊടുക്കാൻ പണം കാണില്ല!"),
 ("A", "അമ്മൂമ്മേ, എന്റെ ഷീറ്റിൽ പന്ത്രണ്ട് മാസം തികയും എന്നാണല്ലോ. ഷീറ്റ് കള്ളം പറഞ്ഞോ?"),
 ("B", "ഷീറ്റ് ആറ് മാസം മുമ്പത്തെ ഊഹം പറഞ്ഞു മോനേ. വിൽപ്പന അതിലും പതുക്കെ വന്നു. നീ പിന്നെ അത് തുറന്നില്ല."),
 ("A", "സത്യം. ഉണ്ടാക്കി, ഇൻവെസ്റ്റർക്ക് അയച്ചു, മറന്നു."),
 ("B", "എല്ലാ മാസവും അവസാനം ഷീറ്റിലെ അക്കവും ശരിക്കുള്ള അക്കവും അടുത്തടുത്ത് വെക്ക്. പണം തീരുന്ന മാസം മാറിയാൽ ഉടനെ അറിയും."),
 ("C", "അപ്പോ ഏഴാം മാസം ഞെട്ടണ്ട. ഇന്ന് തന്നെ പ്ലാൻ മാറ്റാം: ചെലവ് കുറയ്ക്കാം, പണം തേടുന്നത് നേരത്തെ തുടങ്ങാം.")],
 dict(title="പണം തീരുന്ന മാസം", rows=[("ഷീറ്റിലെ വിൽപ്പന", "ഊഹം"), ("ശരിക്കുള്ള വിൽപ്പന", "മാസം തോറും ചേർക്കുക"), ("പണം തീരുന്ന മാസം", "വീണ്ടും കണക്കാക്കുക")], total=("ഷീറ്റ് മറന്നാൽ", "വൈകിയേ അറിയൂ")),
 ["ഷീറ്റ് ഒരിക്കൽ ഉണ്ടാക്കാനല്ല, മാസം തോറും നോക്കാനാണ്.", "ക്യാഷ് ഫ്ലോ, അതായത് പണം വരുന്നതും പോകുന്നതും, ലാഭത്തിന് മുമ്പ് നോക്കുക."],
 "ഉണ്ടാക്കിയ ഷീറ്റ്\nമാസം തോറും തുറക്കുക", topics.CTA_FORECAST, mentor="B", series="കിരണിന്റെ ഫണ്ടിംഗ് യാത്ര", ep=10, next="ഇൻവെസ്റ്റർക്ക് അയച്ച അക്കം മാറി", scene="office", theme="new",
 cap_ml="ആറ് മാസം മുമ്പ് ഉണ്ടാക്കിയ പ്രൊജക്ഷനിൽ പണം 12 മാസം തികയും എന്ന്; ബാങ്ക് സ്റ്റേറ്റ്മെന്റ് പറയുന്നത് 7 മാസം. എല്ലാ മാസാവസാനവും ഷീറ്റിലെ അക്കം ശരിക്കുള്ളതുമായി ഒത്തുനോക്കുക, ക്യാഷ് ഫ്ലോ (പണം വരുന്നതും പോകുന്നതും) വീണ്ടും കണക്കാക്കുക. നിങ്ങൾ അവസാനം ഷീറ്റ് തുറന്നത് എന്ന്?",
 cap_en="Kiran's projection said the cash would last 12 months; the bank statement says 7, because sales came slower and the sheet was never updated. Every month end, put the actual numbers next to the projected ones and work out the cash flow (money in and out) again, so the month the cash runs out never surprises you. When did you last open yours?",
 cap_mg="Aaru maasam mumpu undaakkiya projectionil panam 12 maasam thikayum ennu; bank statement parayunnathu 7 maasam. Ella maasaavasaanavum sheetile akkam sharikkullathumaayi otthunokkuka, cash flow (panam varunnathum pokunnathum) veendum kanakkaakkuka. Ningal avasaanam sheet thurannathu ennu?")
