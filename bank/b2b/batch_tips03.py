# b2b tips 03 (4 Dec, 04:17 refill): theme "tip", SHORT format (4 dialogue lines). One folder per client, a monthly statement of
# account, one named approver on each side. Facts only from topics.FACTS_B2B; good practice otherwise. Not final legal advice;
# no price words in this folder, never our fee.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, S, C, T, topics = _h.duo, _h.S, _h.C, _h.T, _h.topics

duo("bzt009", "corporate_vendor", "A", "courier", "തർക്കം വന്നു.\nകരാർ ഏത് ഫോണിൽ?", [
 ("A","wide","അരവിന്ദേ, ക്ലയന്റ് പറഞ്ഞത് മാറ്റി. കരാറും പിഒയും ഇമെയിലും പല ഫോണിലായി കിടക്കുന്നു."),
 ("V","V","ജയേ, ഓരോ ക്ലയന്റിനും ഒരു ഫോൾഡർ: കരാർ, പിഒ, ഇൻവോയ്സ്, മാറ്റങ്ങളുടെ ഇമെയിൽ."),
 ("A","A","ഇന്ന് മുതൽ പുതിയതെല്ലാം അതിൽ. പഴയത് ഈ ആഴ്ച കൊണ്ട്."),
 ("V","wide","രേഖ കണ്ടെത്താൻ പറ്റിയാലേ ഉപകാരം.")],
 "ഒരു ക്ലയന്റ്,\nഒരു ഫോൾഡർ", topics.CTA_DEAL, theme="tip",
 cap_ml="ഓരോ ബിസിനസ് ക്ലയന്റിനും ഒരു ഫോൾഡർ വെക്കൂ: ഒപ്പിട്ട കരാർ, പിഒ (പർച്ചേസ് ഓർഡർ, അവർ ഔദ്യോഗികമായി ഓർഡർ ചെയ്യുന്ന രേഖ), ഇൻവോയ്സുകൾ, മാറ്റങ്ങൾ സമ്മതിച്ച ഇമെയിലുകൾ. തർക്കം വന്നാൽ രേഖ കണ്ടെത്താൻ പറ്റണം. നിങ്ങളുടെ രേഖകൾ ഇപ്പോൾ എവിടെ?",
 cap_en="Keep one folder per business client: the signed agreement, POs (purchase orders, their formal order documents), invoices, and the emails that agreed any changes. If a dispute comes, you need to find the paper fast. Where are your documents right now?",
 cap_mg="Oro business client-inum oru folder vekkoo: oppitta karaar, PO (purchase order, avar audyogikamaayi order cheyyunna rekha), invoice-ukal, maattangal sammathicha email-ukal. Tharkkam vannaal rekha kandetthaan pattanam. Ningalude rekhakal ippol evide?")

duo("bzt010", "distributor_deal", "B", "petrolpump", "ബയറുടെ കണക്കും\nനിന്റെ കണക്കും ഒത്തില്ല", [
 ("A","wide","ഷിബൂ, ഡീലർ പറയുന്നു രണ്ട് ഇൻവോയ്സ് കിട്ടിയില്ലെന്ന്. ആറ് മാസം കഴിഞ്ഞാണ് അറിഞ്ഞത്."),
 ("V","V","സന്തോഷേ, എല്ലാ മാസവും ഒരു സ്റ്റേറ്റ്മെന്റ് അയക്ക്: ഇൻവോയ്സുകൾ, കിട്ടിയ പണം, ബാക്കി."),
 ("A","A","വ്യത്യാസം ഉണ്ടെങ്കിൽ ആ മാസം തന്നെ തീർക്കാം."),
 ("V","wide","മാസം ഒരു ഒത്തുനോക്കൽ.")],
 "മാസം തോറും\nഒരു സ്റ്റേറ്റ്മെന്റ്", topics.CTA_DEAL, theme="tip",
 cap_ml="സ്ഥിരം ബിസിനസ് കസ്റ്റമർമാർക്ക് എല്ലാ മാസവും ഒരു സ്റ്റേറ്റ്മെന്റ് ഓഫ് അക്കൗണ്ട് അയക്കൂ: ആ മാസത്തെ ഇൻവോയ്സുകൾ, കിട്ടിയ പണം, ബാക്കി. കണക്കിൽ വ്യത്യാസമുണ്ടെങ്കിൽ ആ മാസം തന്നെ കണ്ടെത്താം, മാസങ്ങൾ കഴിഞ്ഞല്ല. ഡീലർമാരുമായി ജോലി ചെയ്യുന്ന ഒരാൾക്ക് അയക്കൂ.",
 cap_en="Send regular business customers a statement of account every month: that month's invoices, payments received and the balance. Any mismatch shows up the same month, not half a year later. Send this to someone who works with dealers.",
 cap_mg="Sthiram business customer-maarkku ella maasavum oru statement of account ayakkoo: aa maasathe invoice-ukal, kittiya panam, baakki. Kanakkil vyathyaasamundenkil aa maasam thanne kandethaam, maasangal kazhinjalla. Dealer-maarumaayi joli cheyyunna oraalkku ayakkoo.")

duo("bzt011", "corporate_vendor", "A", "bank", "മൂന്ന് പേർ, മൂന്ന്\nനിർദേശം. ആരുടേത് ശരി?", [
 ("A","wide","മനോജേ, ക്ലയന്റ് കമ്പനിയിൽ നിന്ന് മൂന്ന് പേർ മൂന്ന് മാറ്റം പറയുന്നു. ഏത് ചെയ്യണം?"),
 ("V","V","ശ്രുതീ, കരാറിൽ ഓരോ ഭാഗത്തും ഒരാളുടെ പേര് എഴുത്: മാറ്റം അംഗീകരിക്കുന്ന ആൾ."),
 ("A","A","ബാക്കി ആര് പറഞ്ഞാലും ആ ആളുടെ ഇമെയിൽ ഓക്കെ കഴിഞ്ഞ് മാത്രം."),
 ("V","wide","ഒരു മാറ്റത്തിന് ഒരു ഓക്കെ.")],
 "ഓരോ ഭാഗത്തും\nഒരു അംഗീകാരി", topics.CTA_DEAL, theme="tip",
 cap_ml="വലിയ ക്ലയന്റിൽ പലരും പല നിർദേശങ്ങൾ തരും. കരാറിൽ ഓരോ ഭാഗത്തും മാറ്റങ്ങൾ അംഗീകരിക്കുന്ന ഒരാളുടെ പേരും ഇമെയിലും എഴുതൂ; മറ്റുള്ളവർ പറയുന്ന മാറ്റം ആ ആളുടെ എഴുതിയ ഓക്കെക്ക് ശേഷം മാത്രം. കമ്പനികളുമായി ജോലി ചെയ്യുന്ന ഒരാൾക്ക് അയക്കൂ.",
 cap_en="With a big client, many people send instructions. Name one person on each side in the agreement, with their email, who approves changes; changes from anyone else go ahead only after that person's written okay. Send this to someone working with companies.",
 cap_mg="Valiya client-il palarum pala nirdeshangal tharum. Karaaril oro bhaagathum maattangal amgeekarikkunna oraalude perum email-um ezhuthoo; mattullavar parayunna maattam aa aalude ezhuthiya okay-kku shesham maathram. Company-kalumaayi joli cheyyunna oraalkku ayakkoo.")
