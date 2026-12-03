# co tips 05 (3 Dec, tips helper): theme="tip", written as 3D scenes (list tips reach less).
# Facts from batch01's checked list (restricted words in names; no minimum paid-up capital; INC-20A within 180 days). No fees, no promised approval.
# Both angles were already in normal co reels but not yet in co tips; new situations (toy rental name, gym trainer's coaching company).
import importlib.util, os
_b1 = importlib.util.spec_from_file_location("b1", os.path.join(os.path.dirname(__file__), "batch01.py")); _m = importlib.util.module_from_spec(_b1); _b1.loader.exec_module(_m)
CTA_START, CTA_NAME, CTA_AFTER, CTA_DOCS = _m.CTA_START, _m.CTA_NAME, _m.CTA_AFTER, _m.CTA_DOCS
S = []
def duo(id, segment, bucket, scene, hook, lines, end, cta, **kw): S.append(dict(id=id, kind="duo3d", scene=scene, names=None, segment=segment, bucket=bucket, hook=hook, lines=lines, end=end, cta=cta, **kw))

duo("kt013", "solo", "A", "library", "കളിപ്പാട്ട വാടക.\nപേര്: \"ടോയ് ബാങ്ക്\"", [
 ("A","wide","അനൂപേ, കളിപ്പാട്ട വാടക കമ്പനിക്ക് പേരിട്ടു: ടോയ് ബാങ്ക്. ക്യൂട്ട് അല്ലേ?"),
 ("V","V","ഗ്രീഷ്മേ, ബാങ്ക്, ഇൻഷുറൻസ് പോലുള്ള നിയന്ത്രിത വാക്ക് പേരിലുണ്ടെങ്കിൽ പേര് തിരിച്ചുവരാം."),
 ("A","A","ഞാൻ സൂക്ഷിക്കുന്നത് പണമല്ല, കരടിപ്പാവയാ!"),
 ("V","wide","എങ്കിലും വാക്ക് മാറ്റ്. പേരിൽ ബാങ്ക് വേണ്ട, പെട്ടി മതി.")],
 "പേരിൽ ബാങ്ക് വേണ്ട,\nപെട്ടി മതി", CTA_NAME, theme="tip",
 cap_ml="കമ്പനി പേരിൽ ബാങ്ക്, ഇൻഷുറൻസ് പോലുള്ള നിയന്ത്രിത വാക്കുകൾ ഉണ്ടെങ്കിൽ, ബിസിനസ് കളിപ്പാട്ടം വാടകയ്ക്ക് കൊടുക്കലായാലും, പേര് തിരിച്ചുവരാം. ആ വാക്ക് ഒഴിവാക്കി രണ്ടോ മൂന്നോ പേര് കരുതുക. നിങ്ങളുടെ കമ്പനി പേരിൽ ഇങ്ങനെ ഒരു വാക്കുണ്ടോ?",
 cap_en="Restricted words like Bank or Insurance in a company name can get the name rejected, even if the business only rents out toys. Drop the word and keep two or three other names ready. Does your planned name have one?",
 cap_mg="Company peril Bank, Insurance pole niyanthritha vaakkukal undenkil, business kalippaattam vaadakaykku kodukkal aayaalum, peru thirichuvaraam. Aa vaakku ozhivaakki rando moonno peru karuthuka. Ningalude company peril ingane oru vaakkundo?")

duo("kt014", "freelancer", "B", "gym", "\"കമ്പനിക്ക് 5 ലക്ഷം\nക്യാപിറ്റൽ വേണം\"", [
 ("V","wide","റിയേ, കമ്പനി തുടങ്ങാൻ അഞ്ച് ലക്ഷം ക്യാപിറ്റൽ കാണിക്കണമെന്ന് ഒരാൾ പറഞ്ഞു."),
 ("A","A","ജസ്റ്റിനേ, പ്രൈവറ്റ് ലിമിറ്റഡിന് മിനിമം ക്യാപിറ്റൽ, അതായത് ഷെയറിന് ഇടേണ്ട മിനിമം, ഇല്ല."),
 ("V","V","അപ്പോ ഒന്നും ഇടണ്ടേ?"),
 ("A","wide","ഷെയറിന് എഴുതിയ തുക കമ്പനി അക്കൗണ്ടിൽ എത്തണം. മിനിമം ഇല്ല, എഴുതിയത് അടയ്ക്കണം.")],
 "മിനിമം ഇല്ല,\nഎഴുതിയത് അടയ്ക്കണം", CTA_AFTER, theme="tip",
 cap_ml="പ്രൈവറ്റ് ലിമിറ്റഡ് കമ്പനിക്ക് മിനിമം പെയ്ഡ്-അപ്പ് ക്യാപിറ്റൽ (ഷെയറിന് ശരിക്കും ഇടുന്ന പണം) ഇല്ല. പക്ഷേ ഷെയറിന് എഴുതുന്ന തുക കമ്പനി അക്കൗണ്ടിൽ എത്തണം, ബിസിനസ് തുടങ്ങി എന്ന് അറിയിക്കുന്ന ഐഎൻസി-20എ ഫോം 180 ദിവസത്തിനുള്ളിൽ. ലക്ഷങ്ങൾ വേണമെന്ന് നിങ്ങളോടും ആരെങ്കിലും പറഞ്ഞോ?",
 cap_en="A private limited company has no minimum paid-up capital (the money shareholders actually put in). But the amount you subscribe for shares must reach the company's account, and INC-20A, the form saying the business has commenced, is due within 180 days. Were you told you need lakhs?",
 cap_mg="Private limited company-kku minimum paid-up capital (sharinu sharikkum idunna panam) illa. Pakshe sharinu ezhuthunna thuka company account-il ethanam, business thudangi ennu ariyikkunna INC-20A form 180 divasathinullil. Lakshangal venamennu ningalodum aarenkilum paranjo?")
