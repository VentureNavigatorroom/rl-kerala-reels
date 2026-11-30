# web tips 03 (30 Nov): tip reels as duo3d scenes, theme="tip". Facts only from topics.FACTS_WEB. No price, instalment, timeline or promised result.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, S, C, T, topics = _h.duo, _h.S, _h.C, _h.T, _h.topics
CTA_WEBSITE = topics.CTA_WEBSITE

# tip (angle 9): four things in the business's name before the build starts
duo("wbt004", "no_website", "B", "office", "ഡെവലപ്പറോട്\nആദ്യ ദിവസം\n4 ചോദ്യം", [
 ("A", "wide", "രാഹുലേ, സൈറ്റോ ആപ്പോ ഉണ്ടാക്കും മുമ്പ് നാല് കാര്യം ബിസിനസിന്റെ പേരിൽ ആണെന്ന് ഉറപ്പാക്കണം."),
 ("A", "A", "ഒന്ന്: ഡൊമെയ്ൻ, അതായത് സൈറ്റിന്റെ അഡ്രസ്സ്. രണ്ട്: അഡ്മിൻ ലോഗിൻ, എല്ലാം നിയന്ത്രിക്കുന്ന പ്രധാന ലോഗിൻ."),
 ("V", "V", "നേഹേ, മൂന്ന്: കോഡിന്റെ കോപ്പി. നാല്: ബാക്കപ്പ് എവിടെ, ആര് എടുക്കും."),
 ("A", "wide", "നാലും എഴുതി വാങ്ങുക. ഉണ്ടാക്കിയ ആൾ പോയാലും സൈറ്റ് നിൽക്കും.")],
 "ഉണ്ടാക്കിയ ആൾ പോയാലും\nസൈറ്റ് നിൽക്കണം", CTA_WEBSITE, theme="tip",
 cap_ml="ബിൽഡ് തുടങ്ങും മുമ്പ് 4 കാര്യം ബിസിനസിന്റെ പേരിൽ: ഡൊമെയ്ൻ (സൈറ്റിന്റെ അഡ്രസ്സ്), അഡ്മിൻ ലോഗിൻ, കോഡിന്റെ കോപ്പി, ബാക്കപ്പ് ആര് എടുക്കും എന്നത്. ഇതിൽ എത്രയെണ്ണം നിങ്ങളുടെ കയ്യിലുണ്ട്?",
 cap_en="Before any website or app build starts, get four things in the business's name, in writing: the domain (your site's address), the admin login, a copy of the code, and who takes backups and where. How many of the four do you hold?",
 cap_mg="Build thudangum mumbu 4 kaaryam business-inte peril: domain (site-inte address), admin login, code-inte copy, backup aaru edukkum ennathu. Ithil ethrayennam ningalude kayyilundu?")

# tip (angle 8): a one-page brief before talking to any tech team
duo("wbt005", "app_idea", "B", "library", "ആപ്പ് ഐഡിയ ഉണ്ട്.\nടെക് ടീമിനെ കാണും\nമുമ്പ് ഒരു പേജ്", [
 ("A", "wide", "അനൂപേ, ടെക് ടീമിനെ കാണും മുമ്പ് ഒരു പേജിൽ മൂന്ന് കാര്യം എഴുതുക."),
 ("A", "A", "ഒന്ന്: ഏത് പ്രശ്നം തീർക്കണം. രണ്ട്: ആരാണ് ഉപയോഗിക്കുക, അവർ ഇപ്പോൾ അത് എങ്ങനെ ചെയ്യുന്നു."),
 ("V", "V", "ഗ്രീഷ്മേ, മൂന്ന്: ആദ്യ വേർഷനിൽ ഏറ്റവും വേണ്ട ഒരു കാര്യം. ഫീച്ചർ ലിസ്റ്റ് പിന്നെ."),
 ("A", "wide", "പ്രശ്നം, ആള്, ഒരു കാര്യം. ഇത്രയും മതി നല്ല തുടക്കത്തിന്.")],
 "പ്രശ്നം, ആള്,\nഒരു കാര്യം", CTA_WEBSITE, theme="tip",
 cap_ml="ആപ്പ് ഐഡിയയുമായി ടെക് ടീമിനെ കാണും മുമ്പ് ഒരു പേജ്: തീർക്കേണ്ട പ്രശ്നം, ആരാണ് ഉപയോഗിക്കുക, ആദ്യ വേർഷനിൽ ഏറ്റവും വേണ്ട ഒരു കാര്യം. നിങ്ങളുടെ ആപ്പ് തീർക്കുന്ന പ്രശ്നം ഒറ്റ വരിയിൽ പറയാമോ?",
 cap_en="Before meeting any tech team with an app idea, write one page: the problem it solves, who will use it and how they do it today, and the one thing the first version must do. Feature lists come later. Can you say your app's problem in one line?",
 cap_mg="App idea-yumaayi tech team-ine kaanum mumbu oru page: theerkkenda prashnam, aaraanu upayogikkuka, aadya version-il ettavum venda oru kaaryam. Ningalude app theerkkunna prashnam otta variyil parayaamo?")

# tip (angle 2): the 30-second phone check of your own site, on mobile data
duo("wbt006", "old_website", "A", "busstop", "സ്വന്തം സൈറ്റ്\nമൊബൈൽ ഡാറ്റയിൽ\nതുറന്നിട്ടുണ്ടോ?", [
 ("A", "wide", "അഖിലേ, ഓഫീസിലെ വൈഫൈയിൽ അല്ല, ബസ്സ്റ്റോപ്പിൽ മൊബൈൽ ഡാറ്റയിൽ സ്വന്തം സൈറ്റ് തുറന്ന് നോക്കൂ."),
 ("V", "V", "ജിബിനേ, നോക്കി. ഒന്ന്: പേജ് തുറക്കാൻ ഒരുപാട് നേരം എടുത്തു. രണ്ട്: അക്ഷരം ചെറുത്."),
 ("A", "A", "മൂന്ന്: വിളിക്കാനുള്ള ബട്ടൺ ഒറ്റ തൊടലിൽ കിട്ടുന്നുണ്ടോ എന്നും നോക്കണം."),
 ("V", "wide", "കസ്റ്റമർ കാണുന്നത് പോലെ നോക്കിയാലേ കുഴപ്പം കാണൂ.")],
 "കസ്റ്റമർ കാണുന്നത്\nപോലെ നോക്കൂ", CTA_WEBSITE, theme="tip",
 cap_ml="സ്വന്തം സൈറ്റ് മൊബൈൽ ഡാറ്റയിൽ ഫോണിൽ തുറന്ന് 3 കാര്യം നോക്കുക: വേഗം തുറക്കുന്നുണ്ടോ, അക്ഷരം വായിക്കാമോ, വിളിക്കാനുള്ള ബട്ടൺ ഒറ്റ തൊടലിൽ കിട്ടുമോ. നിങ്ങളുടെ സൈറ്റ് ഈ ടെസ്റ്റ് ജയിക്കുമോ?",
 cap_en="Open your own website on a phone, on mobile data rather than office Wi-Fi, and check three things: does it load fast, can you read the text, and is the call button one tap away? Would your site pass?",
 cap_mg="Swantham site mobile data-yil phone-il thurannu 3 kaaryam nokkuka: vegam thurakkunnundo, aksharam vaayikkaamo, vilikkaanulla button otta thodalil kittumo. Ningalude site ee test jayikkumo?")
