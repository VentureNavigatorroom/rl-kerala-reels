# co tips 04 (3 Dec, 08:17 run, session A): co had 0 unposted tips. theme="tip", written as 3D scenes (list tips reach less).
# Facts from batch01's checked list (CURRICULUM co angles 5-6 and 8). No fees, no promised approval.
import importlib.util, os
_b1 = importlib.util.spec_from_file_location("b1", os.path.join(os.path.dirname(__file__), "batch01.py")); _m = importlib.util.module_from_spec(_b1); _b1.loader.exec_module(_m)
CTA_START, CTA_NAME, CTA_AFTER, CTA_DOCS = _m.CTA_START, _m.CTA_NAME, _m.CTA_AFTER, _m.CTA_DOCS
S = []
def duo(id, segment, bucket, scene, hook, lines, end, cta, **kw): S.append(dict(id=id, kind="duo3d", scene=scene, names=None, segment=segment, bucket=bucket, hook=hook, lines=lines, end=end, cta=cta, **kw))

duo("kt011", "cofounders", "A", "akshaya", "പേര് ഇഷ്ടപ്പെട്ടു.\nഅപേക്ഷിക്കും മുമ്പ്\n2 ചെക്ക്", [
 ("A","wide","രമേശേട്ടാ, കമ്പനിക്ക് ഒരു പേര് കണ്ടുവെച്ചു. ഇന്ന് തന്നെ അപേക്ഷിക്കാമോ?"),
 ("V","V","സുധേ, രണ്ട് ചെക്ക് ആദ്യം. ഒന്ന്: അതേപോലെയോ സമാനമോ ആയ പേരിൽ കമ്പനിയോ എൽഎൽപിയോ ഉണ്ടോ എന്ന് നോക്ക്."),
 ("A","A","രണ്ടാമത്തേത്?"),
 ("V","wide","ആ പേര് ആരുടെയെങ്കിലും ട്രേഡ്‌മാർക്ക് ആണോ എന്ന്. രണ്ടിലും തട്ടിയാൽ പേര് തിരിച്ചുവരും."),
 ("A","A","അപ്പോ ഒന്നിന് പകരം രണ്ടോ മൂന്നോ പേര് കരുതാം."),
 ("V","wide","പേര് ഇഷ്ടപ്പെടാൻ ഒരു നിമിഷം, ചെക്ക് ചെയ്യാൻ പത്ത് മിനിറ്റ്.")],
 "ഇഷ്ടപ്പെടാൻ ഒരു നിമിഷം,\nചെക്ക് ചെയ്യാൻ\nപത്ത് മിനിറ്റ്", CTA_NAME, theme="tip",
 cap_ml="കമ്പനി പേര് അപേക്ഷിക്കും മുമ്പ് രണ്ട് ചെക്ക്: അതേ അല്ലെങ്കിൽ സമാനമായ പേരിൽ കമ്പനിയോ എൽഎൽപിയോ ഉണ്ടോ, ആ പേര് ആരുടെയെങ്കിലും ട്രേഡ്‌മാർക്ക് ആണോ. രണ്ടോ മൂന്നോ പേര് കരുതി വെക്കുക. നിങ്ങളുടെ പേര് ഇത് രണ്ടും കടന്നോ?",
 cap_en="Two checks before you apply for a company name: is there a company or LLP with the same or a similar name, and is the name someone's trademark? Keep two or three names ready. Did yours pass both?",
 cap_mg="Company peru apekshikkum munpu randu check: athe allenkil samaanamaaya peril company-o LLP-o undo, aa peru aarudeyenkilum trademark aano. Rando moonno peru karuthi vekkuka. Ningalude peru ithu randum kadanno?")

duo("kt012", "salaried", "B", "home", "ഓഫീസ് ഇല്ല.\nഅച്ഛന്റെ വീട്\nരജിസ്റ്റേർഡ് ഓഫീസ് ആക്കാമോ?", [
 ("V","wide","സ്നേഹേ, ഓഫീസ് എടുത്തിട്ടില്ല. അച്ഛന്റെ വീടിന്റെ വിലാസം കമ്പനിയുടെ രജിസ്റ്റേർഡ് ഓഫീസ് ആക്കാമോ?"),
 ("A","A","അരുണേ, ആക്കാം. വീട്ടുടമയുടെ, അതായത് അച്ഛന്റെ, എൻഒസി വേണം. എതിർപ്പില്ല എന്ന ഒപ്പിട്ട കത്ത്."),
 ("V","V","പിന്നെ?"),
 ("A","wide","വിലാസം തെളിയിക്കാൻ പുതിയൊരു കറന്റ് ബില്ലോ വെള്ളത്തിന്റെ ബില്ലോ. അതിലെ വിലാസം അപേക്ഷയിലേതുമായി ഒത്തുപോകണം."),
 ("V","V","എൻഒസിയും ബില്ലും, രണ്ട് കടലാസ്."),
 ("A","wide","വീട് ഓഫീസാക്കാൻ, രണ്ട് കടലാസ് മതി.")],
 "വീട് ഓഫീസാക്കാൻ,\nരണ്ട് കടലാസ്", CTA_DOCS, theme="tip",
 cap_ml="വീട്ടിലെ വിലാസം കമ്പനിയുടെ രജിസ്റ്റേർഡ് ഓഫീസ് ആക്കാം: വീട്ടുടമയുടെ എൻഒസി (എതിർപ്പില്ല എന്ന കത്ത്), അതേ വിലാസമുള്ള പുതിയ കറന്റ് അല്ലെങ്കിൽ വെള്ളത്തിന്റെ ബിൽ. വിലാസം അപേക്ഷയിലേതുമായി ഒത്തുപോകണം. നിങ്ങളുടെ ബില്ലിലെ വിലാസം ശരിയാണോ?",
 cap_en="You can use a home address as the company's registered office: the owner's NOC (a signed no-objection letter) and a recent electricity or water bill at the same address, matching the application. Does the address on your bill match?",
 cap_mg="Veettile vilaasam company-yude registered office aakkaam: veettudamayude NOC (ethirppilla enna kathu), athe vilaasamulla puthiya current allenkil vellathinte bill. Vilaasam apekshayilethumaayi othupokanam. Ningalude bill-ile vilaasam shariyaano?")
