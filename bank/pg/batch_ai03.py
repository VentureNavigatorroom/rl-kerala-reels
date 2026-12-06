# pg: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics

duo('pgd032', 'app_founder_pg', 'A', 'rooftop', 'വെബ്സൈറ്റ് പോളിസി പേജുകൾ എപ്പോഴും വേണോ', [('A', 'wide', 'ശ്യാമേ, ഗേറ്റ്\u200cവേ അപേക്ഷയ്ക്ക് പോളിസി പേജുകൾ ഉണ്ടാക്കി.'), ('V', 'V', 'ആര്യേ, ഇതൊക്കെ എല്ലാ ഗേറ്റ്\u200cവേകളും ചോദിക്കാറുണ്ടോ?'), ('A', 'A', 'ചില പ്രധാന ഗേറ്റ്\u200cവേകൾ ഇപ്പോൾ ഇത് ചോദിക്കുന്നില്ല.'), ('V', 'wide', 'എങ്കിലും വെബ്സൈറ്റ് വിവരങ്ങൾ കൃത്യമായി നൽകുക.')],
 'പോളിസി പേജുകൾ ഇല്ലാതെയും\nചില ഗേറ്റ്\u200cവേകൾ തുടങ്ങാം', topics.CTAS['pg'][0], theme='new',
 cap_ml='ചില പ്രധാന ഓൺലൈൻ പേയ്മെന്റ് ഗേറ്റ്\u200cവേകൾ ഇപ്പോൾ ഓൺബോർഡിംഗ് സമയത്ത് വെബ്സൈറ്റ് പോളിസി പേജുകൾ നിർബന്ധമാക്കാറില്ല. എങ്കിലും ആപ്പ് അല്ലെങ്കിൽ വെബ്സൈറ്റ് വിവരങ്ങൾ നൽകേണ്ടതുണ്ട്. ഇത് പരിശോധിച്ചിട്ടുണ്ടോ?',
 cap_en='Some major online payment gateways no longer require website policy pages at onboarding. However, website or app details are still needed. Have you checked this?',
 cap_mg='Chila pradhana online payment gateways ippol onboarding samayathu website policy pages nirbandhamakkarilla. Enkilum website athava app vivarangal nalkendathundu.')

duo('pgd033', 'service_pro_pg', 'B', 'metro', 'ബിസിനസ് അക്കൗണ്ടിൽ തന്നെ സെറ്റിൽമെന്റ്', [('A', 'wide', 'കിരണേ, വ്യക്തിഗത അക്കൗണ്ടിലേക്ക് പണം വരാൻ നൽകി.'), ('V', 'V', 'അഞ്ജലീ, ഇത് ബിസിനസ് അപേക്ഷയ്ക്ക് അംഗീകരിക്കുമോ?'), ('A', 'A', 'സെറ്റിൽമെന്റ് അക്കൗണ്ട് ബിസിനസ്സിന്റെ പേരിൽ വേണം.'), ('V', 'wide', 'അില്ലെങ്കിൽ അപേക്ഷ നിരസിക്കപ്പെടാം.')],
 'സെറ്റിൽമെന്റ് അക്കൗണ്ട്\nബിസിനസ് പേരിൽ തന്നെ വേണം', topics.CTAS['pg'][1], theme='crm',
 cap_ml='ഓൺലൈൻ പേയ്മെന്റ് ഗേറ്റ്\u200cവേ സെറ്റിൽമെന്റിനായി നൽകുന്ന ബാങ്ക് അക്കൗണ്ട് തീർച്ചയായും ബിസിനസ്സിന്റെ പേരിൽ തന്നെ ആയിരിക്കണം. പേര് മാറിയാൽ അപേക്ഷ നിരസിക്കപ്പെടും. നിങ്ങളുടെ അക്കൗണ്ട് പേര് പരിശോധിച്ചോ?',
 cap_en="The settlement bank account for your online payment gateway must be in the business's name. If names don't match, approval is rejected. Have you checked your account name?",
 cap_mg='Online payment gateway settlement-ayi nalkunna bank account theerchayum business-nte peril thanne ayirikkanam. Peru mariyal apeksha nirasikkapedum.')

duo('pgd034', 'online_seller_pg', 'A', 'home', 'വീഡിയോ KYC പെട്ടെന്ന് തീർക്കാൻ', [('A', 'wide', 'അരുണേ, ഗേറ്റ്\u200cവേ അപേക്ഷയ്ക്ക് വീഡിയോ KYC വന്നു.'), ('V', 'V', 'സ്നേഹേ, എന്തൊക്കെ രേഖകൾ കൈയ്യിൽ വെക്കണം?'), ('A', 'A', 'പാൻ കാർഡും ബിസിനസ് രേഖകളും ഒപ്പം കരുതുക.'), ('V', 'wide', 'മുൻപുള്ള CKYC ഉണ്ടെങ്കിൽ നടപടി വേഗത്തിലാകും.')],
 'വീഡിയോ KYC സമയത്ത്\nരേഖകൾ കൈയ്യിൽ കരുതുക', topics.CTAS['pg'][0], theme='faq',
 cap_ml='ഓൺലൈൻ പേയ്മെന്റ് ഗേറ്റ്\u200cവേ വീഡിയോ KYC സമയത്ത് ആവശ്യമായ രേഖകൾ മുൻകൂട്ടി എടുത്തു വെക്കുക. നിലവിലുള്ള CKYC വിവരങ്ങൾ ഉണ്ടെങ്കിൽ നടപടികൾ കൂടുതൽ വേഗത്തിലാക്കാൻ സഹായിക്കും.',
 cap_en='Keep required documents ready before your online payment gateway video KYC. Existing CKYC records can make the activation process faster. Are your documents ready?',
 cap_mg='Online payment gateway video KYC samayathu avashyaya രേഖകൾ munkootti eduthu vekkuka. Nilavilulla CKYC vivarangal undenkil nadapatikal koodutal vegathilakkan sahajikkum.')
