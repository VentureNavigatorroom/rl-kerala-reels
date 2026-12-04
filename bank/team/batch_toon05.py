# team toon series ep 8 (4 Dec, 08:17 refill), SHORT format. A new manager changes leave rules by word of mouth: the written HR
# policy applies to everyone, changes go in writing to the whole team. Facts only from topics.FACTS_TEAM. No fees, no amounts.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, S, C, T, topics = _h.duo, _h.toon, _h.S, _h.C, _h.T, _h.topics

toon('wxx08', 'hr_policy', 'B', {'A': 'മുനീർ', 'B': 'ഉമ്മൂമ്മ', 'C': 'സാറ'}, 'പുതിയ മാനേജർ:\n"ഇനി ലീവ്\nഎന്റെ ഇഷ്ടം"', [
 ('C', 'മുനീർക്കാ, പുതിയ മാനേജർ പറയുന്നു ലീവ് ഇനി അയാളുടെ ഇഷ്ടം പോലെ എന്ന്.'),
 ('A', 'ഉമ്മൂമ്മാ, നമ്മുടെ എച്ച്ആർ പോളിസിയിൽ ലീവ് നിയമം എഴുതിയിട്ടുണ്ടല്ലോ.'),
 ('B', 'എഴുതിയ നിയമം എല്ലാവർക്കും, മാനേജർക്കും. മാറ്റണമെങ്കിൽ എഴുതി, എല്ലാവരെയും അറിയിച്ച്.'),
 ('A', 'ശരി. ആദ്യ ദിവസം തന്നെ മാനേജർക്ക് പോളിസി വായിക്കാൻ കൊടുക്കാം.')],
 {'title': 'പുതിയ മാനേജർ വന്നാൽ', 'rows': [('ആദ്യ ദിവസം', 'എച്ച്ആർ പോളിസി കൊടുക്കുക'), ('നിയമം', 'എല്ലാവർക്കും ഒന്ന്'), ('മാറ്റം', 'എഴുതി, എല്ലാവരെയും അറിയിച്ച്')], 'total': ('വാക്കാൽ മാറ്റം', 'വേണ്ട')},
 ['മാനേജർ മാറും, പോളിസി നിൽക്കും.', 'മാറ്റം എഴുത്തിൽ മാത്രം.'], 'മാനേജർ മാറും,\nപോളിസി നിൽക്കും', topics.CTA_EXIT,
 mentor='B', series='മുനീറിന്റെ ടീം', ep=8, next='ലാപ്ടോപ്പുമായി പോയ സ്റ്റാഫ്', scene='office', theme='new',
 cap_ml='പുതിയ മാനേജർ വന്നാൽ ആദ്യ ദിവസം തന്നെ എച്ച്ആർ പോളിസി (സമയം, ലീവ്, ഹാജർ, പെരുമാറ്റം, ഫോൺ, ഡാറ്റ എന്നിവയുടെ എഴുതിയ നിയമങ്ങൾ) കൊടുക്കുക. നിയമം എല്ലാവർക്കും ഒന്ന്; മാറ്റം വേണമെങ്കിൽ എഴുതി, ടീമിനെ മുഴുവൻ അറിയിച്ച്. പുതിയ മാനേജരെ എടുക്കുന്ന ഒരാൾക്ക് അയക്കൂ.',
 cap_en="When a new manager joins, give them the HR policy on day one (the written rules on hours, leave, attendance, conduct, devices and data). One rule for everyone; any change goes in writing to the whole team, not by word of mouth. Send this to someone hiring a new manager.",
 cap_mg='Puthiya manager vannaal aadya divasam thanne HR policy (samayam, leave, haajar, perumaattam, phone, data ennivayude ezhuthiya niyamangal) kodukkuka. Niyamam ellaavarkkum onnu; maattam venamenkil ezhuthi, team-ine muzhuvan ariyichu. Puthiya manager-e edukkunna oraalkku ayakkoo.')
