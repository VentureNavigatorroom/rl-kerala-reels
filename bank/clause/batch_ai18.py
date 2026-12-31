# clause: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

desk('clk011', 'dev_contract', 'A', 'ആപ്പ് നിർമ്മിച്ചാൽ\nകോഡ് ആരുടെ?', [('W', 'wide', 'സത്യം പറ, സോഫ്റ്റ്\u200cവെയർ പണിതുകഴിഞ്ഞാൽ ആപ്പിന്റെ കോഡ് എനിക്ക് കിട്ടില്ലേ?'), ('K', 'react:mouth', 'ഇല്ല. കരാറിൽ ഐപി കൈമാറ്റം കൃത്യമായി എഴുതിയില്ലെങ്കിൽ നീ കുടുങ്ങും.'), ('W', 'close', 'ഞാൻ പണം നൽകി ഉണ്ടാക്കിയതല്ലേ, പിന്നെന്തിന് വേറെ എഴുതണം?'), ('K', 'panel:search', 'സുജിത് അങ്ങനെ കരുതി. പക്ഷേ കരാറിൽ ഐപി വെണ്ടറുടെ കയ്യിലായിരുന്നു.'), ('K', 'panel:delivery', 'അവൻ പണം നൽകിയെങ്കിലും സോഴ്സ് കോഡ് കിട്ടാൻ വീണ്ടും അലയേണ്ടി വന്നു.'), ('W', 'think:shield', 'അപ്പോൾ ഫുൾ പേയ്മെന്റ് കഴിഞ്ഞാൽ ഉടനെ അവകാശം മാറുന്ന രീതിയിൽ എഴുതണോ?'), ('K', 'panel:signature', 'അതെ, പണം നൽകുമ്പോൾ തന്നെ ഐപി അവകാശം കമ്പനിക്ക് ലഭിക്കണമെന്ന് വെയ്ക്കണം.'), ('W', 'gag:shake', 'ഇതൊക്കെ നോക്കാതെ ഒപ്പിട്ടാൽ എന്റെ ബിസിനസ് പൂട്ടേണ്ടി വരുമോ!'), ('K', 'wide', 'അതുകൊണ്ട് ഓരോ ക്ലോസും വായിച്ച് മാത്രം കരാറിൽ ഒപ്പിടുക.'), ('W', 'close', 'ഇനി മുതൽ ഞാൻ ശ്രദ്ധിക്കും, നന്ദി!')],
 'സോഴ്സ് കോഡ് അവകാശം\nകരാറിൽ വ്യക്തമാക്കുക', topics.CTAS['clause'][1], example='സുജിത്', theme='new', opener='laptop',
 cap_ml='നിങ്ങളുടെ സോഫ്റ്റ്\u200cവെയർ അല്ലെങ്കിൽ ആപ്പ് നിർമ്മിക്കുമ്പോൾ സോഴ്സ് കോഡ് അവകാശം ആർക്കാണെന്ന് കരാറിൽ വ്യക്തമാണോ? ഐപി കൈമാറ്റത്തെക്കുറിച്ച് അറിഞ്ഞിരിക്കേണ്ട കാര്യങ്ങൾ ഇതാ.',
 cap_en='Who owns the source code of your app? Ensure the contract clearly assigns IP rights to your company upon payment to avoid future disputes.',
 cap_mg='Ningalude app source code avakasham ningalkku thanneyano? IP rights transfer businessil valare pradhanamanu. Comment REDFLAG to know more.')

