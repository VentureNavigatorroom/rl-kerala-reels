# team toon series ep 7 (4 Dec, 04:17 refill), SHORT format (4 dialogue lines). Business is slow and the owner wants to say
# "don't come from next week": notice as in the appointment letter, wages within two working days (Code on Wages s.17(2)),
# doubts to a labour lawyer. Facts only from topics.FACTS_TEAM. No fees, no amounts.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, S, C, T, topics = _h.duo, _h.toon, _h.S, _h.C, _h.T, _h.topics

toon('wxx07', 'final_settlement', 'B', {'A': 'മുനീർ', 'B': 'ഉമ്മൂമ്മ', 'C': 'സാറ'}, 'കച്ചവടം കുറഞ്ഞു.\n"അടുത്ത ആഴ്ച മുതൽ\nവരണ്ട"?', [
 ('A', 'ഉമ്മൂമ്മാ, കച്ചവടം കുറവാ. സാറയോട് അടുത്ത ആഴ്ച മുതൽ വരണ്ട എന്ന് പറയട്ടെ?'),
 ('B', 'അവളുടെ അപ്പോയിന്റ്മെന്റ് ലെറ്ററിൽ നോട്ടീസ് എത്രയെന്ന് നോക്ക്. അതുപോലെ വേണം.'),
 ('C', 'അവസാന ശമ്പളം എപ്പോ കിട്ടും?'),
 ('B', 'പോകുന്ന ദിവസം മുതൽ രണ്ട് പ്രവൃത്തി ദിവസത്തിനകം. സംശയം വന്നാൽ ലേബർ വക്കീലിനോട്.')],
 {'title': 'നോട്ടീസ് കൊടുക്കുമ്പോൾ', 'rows': [('നോട്ടീസ്', 'ലെറ്ററിലുള്ളതുപോലെ'), ('കാരണം', 'നേരിട്ട്, മര്യാദയോടെ'), ('അവസാന ശമ്പളം', '2 പ്രവൃത്തി ദിവസം')], 'total': ('സംശയം', 'ലേബർ വക്കീൽ')},
 ['നോട്ടീസ് ലെറ്ററിലുള്ളതുപോലെ.', 'അവസാന ശമ്പളം വൈകിക്കരുത്.'], 'വാക്കല്ല,\nലെറ്ററിലെ നോട്ടീസ്', topics.CTA_EXIT,
 mentor='B', series='മുനീറിന്റെ ടീം', ep=7, next='പുതിയ മാനേജർ വന്നപ്പോൾ', scene='office', theme='faq',
 cap_ml='കച്ചവടം കുറഞ്ഞ് ഒരാളെ പിരിച്ചുവിടേണ്ടി വന്നാൽ: അപ്പോയിന്റ്മെന്റ് ലെറ്ററിലെ നോട്ടീസ് പാലിക്കുക, നേരിട്ട് മര്യാദയോടെ പറയുക. വേതന നിയമം (Code on Wages) പ്രകാരം അവസാന ശമ്പളം പോകുന്ന ദിവസം മുതൽ രണ്ട് പ്രവൃത്തി ദിവസത്തിനകം; ഗ്രാറ്റുവിറ്റി പോലുള്ളവയ്ക്ക് അവയുടെ സമയം. സംശയങ്ങൾ ലേബർ വക്കീലിനോട്. ചെറിയ ബിസിനസ് നടത്തുന്ന ഒരാൾക്ക് അയക്കൂ.',
 cap_en='If slow business means letting someone go: follow the notice in the appointment letter and tell them in person, politely. Under the Code on Wages the final wages are due within two working days of leaving; gratuity and some other dues follow their own timelines. Take doubts to a labour lawyer. Send this to someone running a small business.',
 cap_mg='Kachavadam kuranju oraale pirichuvidendi vannaal: appointment letter-ile notice paalikkuka, nerittu maryaadayode parayuka. Code on Wages prakaaram avasaana shambalam pokunna divasam muthal randu pravrutthi divasathinakam; gratuity polullavaykku avayude samayam. Samshayangal labour vakkeelinodu. Cheriya business nadathunna oraalkku ayakkoo.')
