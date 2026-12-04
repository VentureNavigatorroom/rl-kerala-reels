# FSSAI correction (4 Dec 2026): some posted FSSAI reels (fs045, fsd006) told viewers the annual return continues for every
# registration / licence. FSSAI's annual return (Form D-1) is filed online on FoSCoS by 31 May, for the previous financial year,
# by licensed manufacturers (incl. repackers, relabellers), importers and manufacturer-exporters; retailers, distributors,
# storage / transport businesses and petty registration holders don't file it at present (FSSAI advisory 16 Apr 2024; FoSCoS
# licensing FAQ Q47, Q95, Q96). Modelled on fsfix04: a plain apology, the correct fact with source and date, the wrong claim
# not repeated on screen. Unposted scripts with the same wording were fixed in place (fsd009, fst014, fsy11, fst019).
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "../_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
toon, S, C, T, topics = _h.toon, _h.S, _h.C, _h.T, _h.topics

toon("fsfix05", "cafe_owner", "B", {"A": "സുമ", "B": "അമ്മൂമ്മ"}, "ഒരു തിരുത്ത്:\nFSSAI വാർഷിക റിട്ടേൺ\nആർക്ക്?", [
 ("A", "അമ്മൂമ്മേ, വാർഷിക റിട്ടേൺ ആര് ഫയൽ ചെയ്യണം എന്ന് നമ്മുടെ ചില റീലുകളിൽ തെറ്റായി പറഞ്ഞു."),
 ("B", "അത് നമ്മുടെ തെറ്റാണ് മോളേ. കണ്ട എല്ലാവരോടും ഞങ്ങൾ ക്ഷമ ചോദിക്കുന്നു."),
 ("A", "അപ്പോ ശരി ഏതാ?"),
 ("B", "ലൈസൻസുള്ള നിർമ്മാതാക്കളും ഇറക്കുമതിക്കാരും ഫോം D-1, മെയ് 31-നകം FoSCoS-ൽ. ചെറിയ രജിസ്ട്രേഷനും കടകൾക്കും ഇപ്പോൾ ഇല്ല.")],
 dict(title="FSSAI വാർഷിക റിട്ടേൺ\n(ഫോം D-1)", rows=[("ലൈസൻസുള്ള നിർമ്മാതാവ്", "ഫയൽ ചെയ്യണം"), ("ഇറക്കുമതിക്കാർ", "ഫയൽ ചെയ്യണം"), ("ചെറിയ രജിസ്ട്രേഷൻ, കടകൾ", "ഇപ്പോൾ വേണ്ട")], total=("അവസാന തീയതി", "മെയ് 31")),
 ["റിട്ടേൺ FoSCoS-ൽ ഓൺലൈനായി മാത്രം.", "തെറ്റ് കണ്ടാൽ കമന്റ് ചെയ്യൂ, ഞങ്ങൾ തിരുത്തും."],
 "തെറ്റിന് ക്ഷമിക്കണം.\nഇതാണ് ശരി.", topics.CTA_FSSAI, mentor="B", series="സുമയുടെ ഹോം ബേക്കറി", scene="shop",
 theme="correction", corrects="fs045",
 source="https://fssai.gov.in/docs/whatsnew/advisories-orders/661e73c35373eRevised%20annual%20return.pdf", as_of="2024-04-16", expires="2027-03-31",
 cap_en="We're sorry. Some of our FSSAI reels got wrong who has to file the FSSAI annual return. The correct rule (FSSAI advisory, 16 April 2024, and the FoSCoS licensing FAQ): the annual return, Form D-1, is filed online on FoSCoS (FSSAI's online portal) by 31 May for the previous financial year by licensed manufacturers (including repackers and relabellers), importers and manufacturer-exporters. Retailers, distributors, storage and transport businesses and petty (small) registration holders don't file it at present. The yearly payment to FSSAI still continues for everyone. Spot a mistake? Comment and we'll correct it.",
 cap_ml="ക്ഷമിക്കണം. FSSAI വാർഷിക റിട്ടേൺ ആര് ഫയൽ ചെയ്യണം എന്ന കാര്യം ഞങ്ങളുടെ ചില റീലുകളിൽ തെറ്റി. ശരിയായ നിയമം (FSSAI അഡ്വൈസറി, 16 ഏപ്രിൽ 2024; FoSCoS ലൈസൻസിംഗ് FAQ): വാർഷിക റിട്ടേൺ (ഫോം D-1) ലൈസൻസുള്ള നിർമ്മാതാക്കൾ (റീപാക്ക്, റീലേബൽ ചെയ്യുന്നവർ ഉൾപ്പെടെ), ഇറക്കുമതിക്കാർ, നിർമ്മിച്ച് കയറ്റുമതി ചെയ്യുന്നവർ എന്നിവർ കഴിഞ്ഞ സാമ്പത്തിക വർഷത്തേത് മെയ് 31-നകം FoSCoS-ൽ (FSSAI-യുടെ ഓൺലൈൻ പോർട്ടൽ) ഫയൽ ചെയ്യണം. കടകൾ, വിതരണക്കാർ, സ്റ്റോറേജ്, ട്രാൻസ്പോർട്ട്, ചെറിയ (petty) രജിസ്ട്രേഷൻ ഉള്ളവർ ഇപ്പോൾ ഇത് ഫയൽ ചെയ്യേണ്ട. FSSAI-ക്കുള്ള വാർഷിക അടവ് എല്ലാവർക്കും തുടരും. തെറ്റ് കണ്ടാൽ കമന്റ് ചെയ്യൂ, ഞങ്ങൾ തിരുത്തും.",
 cap_mg="Kshamikkanam. FSSAI annual return aaru file cheyyanam enna kaaryam njangalude chila reels-il thetti. Shariyaaya niyamam (FSSAI advisory, 16 April 2024; FoSCoS licensing FAQ): annual return (Form D-1) licence-ulla nirmaathaakkal (repack, relabel cheyyunnavar ulppede), import cheyyunnavar, nirmichu export cheyyunnavar ennivar kazhinja financial year-ilethu May 31-nakam FoSCoS-il (FSSAI-yude online portal) file cheyyanam. Kadakal, vitharanakkaar, storage, transport, cheriya (petty) registration ullavar ippol ithu file cheyyenda. FSSAI-kkulla annual payment ellavarkkum thudarum. Thettu kandaal comment cheyyu, njangal thiruthum.")
