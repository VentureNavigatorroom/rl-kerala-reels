# b2b toon series ep 7 (4 Dec, 04:17 refill), SHORT format (4 dialogue lines). A customer abroad orders by email: references,
# a signed agreement with an advance, dispute resolution and place written in. Facts only from topics.FACTS_B2B. Not final legal
# advice; no price words in this folder, never our fee.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, S, C, T, topics = _h.duo, _h.toon, _h.S, _h.C, _h.T, _h.topics

toon('bzx07', 'first_b2b_client', 'B', {'A': 'ഹരി', 'B': 'അപ്പൂപ്പൻ'}, 'ദുബായിൽ നിന്ന് ഓർഡർ.\nഎല്ലാം ഇമെയിലിൽ', [
 ('A', 'അപ്പൂപ്പാ, ദുബായിലെ ഒരു കമ്പനി വലിയ ഓർഡർ തന്നു. എല്ലാം ഇമെയിലിൽ. പണി തുടങ്ങട്ടെ?'),
 ('B', 'ആദ്യം അവരെ അറിയുന്നവരോട് ചോദിക്ക്. പിന്നെ ഒപ്പിട്ട കരാർ, അഡ്വാൻസോടെ.'),
 ('A', 'തർക്കം വന്നാലോ? അവർ വേറെ രാജ്യത്ത്.'),
 ('B', 'തർക്കം എങ്ങനെ, എവിടെ തീർക്കും എന്ന് കരാറിൽ എഴുതണം. വലിയ ഡീൽ വക്കീലിനെ കാണിക്ക്.')],
 {'title': 'വിദേശ കസ്റ്റമർ', 'rows': [('ആദ്യം', 'റഫറൻസ് ചെക്ക്'), ('കരാർ', 'ഒപ്പിട്ടത്, അഡ്വാൻസോടെ'), ('തർക്കം', 'എവിടെ എന്ന് എഴുതുക')], 'total': ('വലിയ ഡീൽ', 'വക്കീലിനെ കാണിക്കുക')},
 ['ദൂരെയുള്ള കസ്റ്റമർക്കും ഒപ്പിട്ട കരാർ.', 'തർക്കം തീർക്കുന്ന സ്ഥലം ആദ്യമേ എഴുതുക.'], 'ദൂരം കൂടുമ്പോൾ\nകരാർ വ്യക്തമാകണം', topics.CTA_DEAL,
 mentor='B', series='ഹരിയുടെ ആദ്യ കമ്പനി ഡീൽ', ep=7, next='വലിയ കമ്പനിയുടെ വെണ്ടർ ഫോം', scene='office', theme='faq',
 cap_ml='ഹരിയുടെ ആദ്യ കമ്പനി ഡീൽ, എപ്പിസോഡ് 7: വിദേശത്തുള്ള കസ്റ്റമർ ഇമെയിലിൽ വലിയ ഓർഡർ തന്നാൽ ആദ്യം അവരെ അറിയുന്നവരോട് ചോദിക്കൂ (റഫറൻസ്), പിന്നെ ഒപ്പിട്ട കരാർ: സ്കോപ്പ്, പേയ്‌മെന്റ് ഘട്ടങ്ങളും അഡ്വാൻസും, ഡെലിവറി, തർക്കം എങ്ങനെ എവിടെ തീർക്കും. ഇത് പൊതുവായ വിവരം; വലിയ ഡീലുകൾ വക്കീലിനെ കാണിക്കുക. വിദേശ ഓർഡർ കിട്ടിയ ഒരാൾക്ക് അയക്കൂ.',
 cap_en="Hari's First Company Deal, episode 7: if a customer abroad sends a big order by email, first ask people who know them (references), then sign an agreement: scope, payment milestones with an advance, delivery, and how and where disputes will be settled. General information; show big deals to a lawyer. Send this to someone with an order from abroad.",
 cap_mg='Hariyude aadya company deal, episode 7: videshathulla customer email-il valiya order thannaal aadyam avare ariyunnavarodu chodikkoo (reference), pinne oppitta karaar: scope, payment ghattangalum advance-um, delivery, tharkkam engane evide theerkkum. Ithu pothuvaaya vivaram; valiya deal-ukal vakkeeline kaanikkuka. Videsha order kittiya oraalkku ayakkoo.')
