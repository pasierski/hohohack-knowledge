# e2e — sponsor presentation

- Source: audio recording `E2e.m4a` (4:54), recorded at the hackathon opening on 2026-12-12 (date of upload).
- Language: Polish
- Method: automatic speech recognition (faster-whisper, large-v3-turbo, local). **Machine transcript, not reviewed by a human** — names and numbers may be misheard. Timestamps are [mm:ss] from the start of the recording.
- Status: source evidence (spoken presentation). Verify rules, numbers and URLs against the official written brief / BuilderBase before relying on them.

Likely mis-recognitions (unverified): "e2i nie pali klotenów" = e2e does not burn tokens; "aplikacje notatywne" = native apps; "ogilną" = mobile; "kodkoda, kodeksa, kursora" = Claude Code, Codex, Cursor; "bez agentem" = with the agent; "zjelają" unclear (a CLI command).

## Transcript

[00:01] Bardzo miło tutaj być, zawsze fajnie być na hackathonach. Ja w tamtym roku to chyba
[00:13] byłem na 10 czy 15 hackathonach i też duża część E2E powstała na hackathonach. Tam poznałem
[00:19] pierwszych inwestorów, tam poznałem dużo osób, które mi bardzo pomogły z budowaniem E2E,
[00:23] także mam nadzieję, że też tutaj poszano takie relacje, które może niektórym wam pomogą
[00:30] budować kolejne start-upy tutaj w Warszawie. Ja dzisiaj chciałem powiedzieć chwilkę o E2E
[00:37] i czym jest E2E, bardzo szybko, co robimy, bo dużo się ostatnio zmieniało.
[00:44] Także E2E to jest narzędzie do testowania czegokolwiek tak naprawdę.
[00:49] Mamy aplikacje mobilne, webowe, aplikacje notatywne, desktopowe, na Maca, na Windowsa
[00:56] też elektronowe, czyli takie jak Discord, Slack i tak dalej. I co jest fajne to, że E2E działa
[01:02] działa wszędzie, czyli można pomóc jakiegoś agenta i po prostu nie myśli o tym
[01:08] testowaniu, ale dać agentowi e2e.com i dzięki temu może agent testować.
[01:16] Proszę o następny slaj. E2E jest o tyle fajny, że można testy definiować po angielsku,
[01:23] czyli jak tutaj widzimy, nie wiem, jak w tym ekranie, ale zamiast zdefiniowania testów,
[01:29] że kliknij ten przycisk, później to powinno się pojawić, można zdefiniować test po angielsku,
[01:35] po prostu, czyli na przykład tutaj apply the discount code SUMMER i agent postara się otworzyć aplikację,
[01:42] przeklikać i wykonać tą akcję, która jest tutaj wpisana i tak generalnie działa.
[01:50] Także już z perspektywy dewelopera nie trzeba mówić o tym, co dokładnie,
[01:55] jak i wszystkim można kliknąć i szczególnie na hackathonach, na aplikacje się bardzo szybko
[02:00] rozwijają i dzięki temu bardzo szybko się zmieniają, jakby UI się szybko zmienia.
[02:05] Także jeżeli akcja jest definiwania po angielsku, to się adaptuje do zmian.
[02:10] I co najlepsze, to e2i nie pali klotenów tak szybko, czyli pierwsze odpala się agent,
[02:19] agent przeklikuje tą aplikację ogilną, webową i znajduje ścieżkę, jak rozwiązać tą akcję,
[02:26] jak osiągnąć ten cel i później wszystkie następne ramy, wszystkie następne odpalenia
[02:31] odpalają się z cache'a, czyli są tak naprawdę co na darmo i w momencie,
[02:35] kiedy coś się zmieni po stronie aplikacji, doda się jakiś nowy feature,
[02:39] czy zmieni się UI, to agent jest w stanie nie używać cache'a i rozwiązać jakąś ścieżkę
[02:48] bez agentem i dalej zrobić coś takiego, że jest w stanie zweryfikować,
[02:54] czy dodana akcja działa i nie kończymy z czymś takim, że testy cały czas nie działają,
[02:59] trzeba je update'ować.
[03:02] Tutaj jest przykład właśnie, że jak mamy akcję, która tutaj polega na tym,
[03:07] żeby apply the discount code summer i tu mamy jedną wersję aplikacji,
[03:11] gdzie jesteśmy w koszulku i możemy wpisać kod summer,
[03:15] ale przyszedł design, zmieniło się coś w aplikacji i teraz wszystkie testy,
[03:20] które były takie statyczne, polideterministyczne, to nie przeszły,
[03:25] bo się zmieniło UI i teraz, żeby dodać kod w koszulku,
[03:29] to trzeba tutaj kliknąć przycisk i pokazuje się dialog.
[03:33] Dzięki temu, że E2E jest w stanie się dostosować do aplikacji,
[03:37] to ten test dalej przychodzi, bo ten feature dalej działa,
[03:41] a już nie musimy marnować czasu, żeby poprawiać te testy.
[03:45] Także to jest generalnie tak bardzo high level'owo,
[03:49] jak działa agentowo API w E2E.
[03:53] I E2E integruje się, jak już mówiłem, ze wszystkimi możliwymi sposobami
[03:57] developowania software'u, także można odpalać je z CLI'a,
[04:03] można też odpalać je z jakichkolwiek agenta, z kodkoda, z kodeksa,
[04:07] z kursora i można powiedzieć po prostu, żeby użyć e2e.com,
[04:11] żeby przetestować aplikacje, zapisać testy,
[04:13] setup jest bardzo prosty, zajmuje dosłownie kilka minut
[04:17] i można to w pełni zrobić agentowo.
[04:19] I to daje generalnie taką, taką pewność,
[04:25] że wszystko, nad czym teraz agent do kodowania pracuje,
[04:31] działa poprawnie.
[04:33] I jak mówię, proszę o zostanę slajdu.
[04:35] Setup jest bardzo prosty.
[04:37] Wystarczy powiedzieć, albo opalić ją komendę,
[04:40] zjelają, albo powiedzieć go to E2E.com and just use it.
[04:44] I to jest generalnie E2E.com,
[04:47] i tak powodzę na programowanie. Dzięki.
