# W40 learner review 002 (targeted recheck): coverage

Accepted candidate: 461c6129ad50d4c35315c298819c7b0b11658d98
Previous candidate (review 001): c00f127e1ceccb5583479b9aacddcdfdcb0ce4ff
Decisions revision (unchanged blob): c00f127e1ceccb5583479b9aacddcdfdcb0ce4ff
Fixed EN source: d63eadfadc0f2615c8266870c5c8a3d61ddf273f; RU base: 189360b894a2237d611d6c6e5854603886f31ee1

## What this recheck covers

- Whole-tree diff 001 -> 002: exactly 4 files, 10 changed lines (kanji/展.md, 敵.md, 煮.md, 眺.md); commit parent is the 001 candidate.
- Re-evaluated: every changed line in the repaired revision, with the surrounding section and the EN counterpart; the new 煮 and 眺 titles against all 1168 kanji titles in the repaired tree and the related word labels.
- Return gaps from review 001 closed with numbered bounded returns: raw lines 1-15 (1-17 for 煮 and 眺) of the EN target and repaired RU for 22 new lessons; EN target 駄 1-15. 井 not requested (already corroborated); RU 駄 was returned whole in review 001 and its blob is unchanged.
- Four presence-edit words: whole affected explanatory section in EN target, RU base and final (exact line ranges below).
- Not repeated: the semantic review of the 72 unchanged cards (covered by review 001; identity shown by blob below), the 24 assets (mechanical identity only), and optional items O1-O7.

## 76 cards (repaired revision)

Format: n. path | class | 001 blob -> 002 blob | 002 raw sha256 | bytes | recheck scope

01. kanji/井.md | new lesson (whole text reviewed in 001) | e019f190e8eeddef36e576955b8f8b132e7d5054 = e019f190e8eeddef36e576955b8f8b132e7d5054 | 969b4a37841d3ec7d15becb36e84a233de553d1b107ef7335ae4fe72fcb141f2 | 5678 | unchanged blob; 001 review carries over; header already corroborated in 001
02. kanji/妨.md | new lesson (whole text reviewed in 001) | c23aeb42b6addfcf3f7dab326834d443dfc1da0e = c23aeb42b6addfcf3f7dab326834d443dfc1da0e | 1b466edfe650557cc108073118f153a5075c34131ec3b785792503fc32323c52 | 4845 | unchanged blob; 001 review carries over; header returned EN 1-15 / RU 1-15
03. kanji/嫁.md | new lesson (whole text reviewed in 001) | d99a8658e489a474a8187ab31865a5a631520a31 = d99a8658e489a474a8187ab31865a5a631520a31 | 44ebdb027973ec2b22d81f01fef9f3f897170ac338acb084cb91ff63f6525ff3 | 6387 | unchanged blob; 001 review carries over; header returned EN 1-15 / RU 1-15
04. kanji/嫌.md | new lesson (whole text reviewed in 001) | f7ea8621452c022bcdd40e8e48e1640684ebe501 = f7ea8621452c022bcdd40e8e48e1640684ebe501 | 2d4e55cf833bfbe5636a0e4d798cd625121f3bc6d161b51d09e72e7b206816d0 | 7826 | unchanged blob; 001 review carries over; header returned EN 1-15 / RU 1-15
05. kanji/展.md | new lesson (whole text reviewed in 001) | 06482dd20c83b202c4915340f8ffa0235b8fdfa9 -> 6393d3d3d9dfafe7bcb50fa75ff2c5cf107d52c4 | e199f80a1c5eeb0392b35dd36f0f2baf2a17b097793138ff2c984baf32ba6a03 | 4646 | REPAIRED, re-reviewed: line 23 (F2); header returned EN 1-15 / RU 1-15
06. kanji/崩.md | new lesson (whole text reviewed in 001) | fc1710998160ec0423704d0c82b76603b6ed4e36 = fc1710998160ec0423704d0c82b76603b6ed4e36 | 5dcefb65f920292e48f8368e1f4a5f3afc4f48cc44a5b1b81fb3da8e98d04a14 | 6659 | unchanged blob; 001 review carries over; header returned EN 1-15 / RU 1-15
07. kanji/怠.md | new lesson (whole text reviewed in 001) | 105c4fdb684160528efb98e4628d108c6d63a52a = 105c4fdb684160528efb98e4628d108c6d63a52a | e6c8be41c7c32fc9951176b9e015b8e580e3c49439ae18dcd87f774fb7ce5c48 | 5853 | unchanged blob; 001 review carries over; header returned EN 1-15 / RU 1-15
08. kanji/態.md | new lesson (whole text reviewed in 001) | a7d08e05e51314ab22ada51d8635b21f6c46a90e = a7d08e05e51314ab22ada51d8635b21f6c46a90e | 9f9c8c54f9e46e1c842aef1216d3132bb60c1719237359045d0201d20b4705c8 | 5054 | unchanged blob; 001 review carries over; header returned EN 1-15 / RU 1-15
09. kanji/救.md | new lesson (whole text reviewed in 001) | effe2b2071da7307dd13fb004dcb1923d8c9ec62 = effe2b2071da7307dd13fb004dcb1923d8c9ec62 | baa018cb999bc124cec1f08f18db6cdaf4432a541bae12f36b8658a78bbfbbc5 | 6130 | unchanged blob; 001 review carries over; header returned EN 1-15 / RU 1-15
10. kanji/敵.md | new lesson (whole text reviewed in 001) | de8ed64a87582b7865a6b27c8d049459bde00a1d -> 79a59ce53de9ceabc4ef09447895f834b1876cf7 | 899a3aac504dbd38a4d135f1353e56e259d38eeb0173a178f038010f876cf705 | 8538 | REPAIRED, re-reviewed: line 23 (F5); header returned EN 1-15 / RU 1-15
11. kanji/棚.md | new lesson (whole text reviewed in 001) | 87b9c9914add5970e216408d99625fbf69fc2c4e = 87b9c9914add5970e216408d99625fbf69fc2c4e | 67e4fb2ba423d160948801de141257983a65dd2953b1b3a0bb5ec000699836ca | 6167 | unchanged blob; 001 review carries over; header returned EN 1-15 / RU 1-15
12. kanji/滅.md | new lesson (whole text reviewed in 001) | d52839c290226bea2e15f6c812231ce77cd8fbc7 = d52839c290226bea2e15f6c812231ce77cd8fbc7 | c8f3d3bd7bbd94042b448fb2c31bf787f49aaaba3d21d232eb10e2c4e912fe3a | 7127 | unchanged blob; 001 review carries over; header returned EN 1-15 / RU 1-15
13. kanji/災.md | new lesson (whole text reviewed in 001) | 968b4eed443f0e13a415767cee7c21c80f6efffc = 968b4eed443f0e13a415767cee7c21c80f6efffc | 6d9813861ed92cba5692258166cb6b02f0776137bec263b27d060779ea0365ca | 5455 | unchanged blob; 001 review carries over; header returned EN 1-15 / RU 1-15
14. kanji/炊.md | new lesson (whole text reviewed in 001) | 00a0507be211362b83228d55d246ac333990172e = 00a0507be211362b83228d55d246ac333990172e | 435d1abb35e8835b9da0fd98863ca45dc876df60e7a31b3b17f0a84c989790ce | 5856 | unchanged blob; 001 review carries over; header returned EN 1-15 / RU 1-15
15. kanji/煮.md | new lesson (whole text reviewed in 001) | 4293e08a134b52c6112d72e9099c79e3979c0414 -> 9654059aae494a6a21605a3ad60917bedd1036f3 | 73407349db528636aa812e25e2a28f6490c141d4e2c42d6f3bbc43053ce3e67a | 7047 | REPAIRED, re-reviewed: lines 3, 17, 34, 37, 47 (F1, F4); header returned EN 1-17 / RU 1-17
16. kanji/異.md | new lesson (whole text reviewed in 001) | dbb69802387c38f094bbf795e59bd9f2254616b5 = dbb69802387c38f094bbf795e59bd9f2254616b5 | 43fcd8a655dc138ab8a76d4cf5aef4c0019fc59f4db7b1b12e6cd0d2fd2bcf60 | 6996 | unchanged blob; 001 review carries over; header returned EN 1-15 / RU 1-15
17. kanji/盛.md | new lesson (whole text reviewed in 001) | 502912e185c0a5e2caad6b78c5ccdf7d33f82752 = 502912e185c0a5e2caad6b78c5ccdf7d33f82752 | fdee1256ab8c3d107625ea1fb3aa60333a17e0e389e762410e8f795a2593f1e2 | 8135 | unchanged blob; 001 review carries over; header returned EN 1-15 / RU 1-15
18. kanji/眺.md | new lesson (whole text reviewed in 001) | 44c2c56db507d07df7c3deaad2c5cd65ae6a5f18 -> 9d1f6df5daa08659c7555489867b5e571138de94 | 87fa060a369dda3ec2d73d90ac60e15d99de8da5c8dddffec00fe949712385e8 | 4917 | REPAIRED, re-reviewed: lines 3, 17, 34 (F3); header returned EN 1-17 / RU 1-17
19. kanji/瞬.md | new lesson (whole text reviewed in 001) | 5f2ac8afdfd918f77941a888cd0414359c58cde4 = 5f2ac8afdfd918f77941a888cd0414359c58cde4 | 7f12c4889044453f3ceb1208664d4c9ca44d08089ab4746a24ee762eb4166e61 | 5811 | unchanged blob; 001 review carries over; header returned EN 1-15 / RU 1-15
20. kanji/砕.md | new lesson (whole text reviewed in 001) | fb0446eb4cc9e0fc6f8d2ff1247a2898f853be4c = fb0446eb4cc9e0fc6f8d2ff1247a2898f853be4c | 003655fefe4b5bdbf9fd10472eb3f6bb49363e93470a5c062f616130a671dd98 | 6235 | unchanged blob; 001 review carries over; header returned EN 1-15 / RU 1-15
21. kanji/覧.md | new lesson (whole text reviewed in 001) | 6f2c1af93338f71e3894461131699a35d30bfec7 = 6f2c1af93338f71e3894461131699a35d30bfec7 | 7b7aa32b4475c347a2fdebe3db972d829c649300fbce7ec7bb600ab70f89c0a6 | 5980 | unchanged blob; 001 review carries over; header returned EN 1-15 / RU 1-15
22. kanji/診.md | new lesson (whole text reviewed in 001) | 8cdd7434a39aafbfb77a6a4a29182fe7c7a4cad9 = 8cdd7434a39aafbfb77a6a4a29182fe7c7a4cad9 | ac397dbd250a329d2b6552089e776859f93f6f664d04d6d841d2e9d1673bdcfb | 4559 | unchanged blob; 001 review carries over; header returned EN 1-15 / RU 1-15
23. kanji/輩.md | new lesson (whole text reviewed in 001) | fcc43e23830eebad36d04525291ab657cd63c06a = fcc43e23830eebad36d04525291ab657cd63c06a | 2752b50c70f0133a2210a3993790eb4989051aac97459179983661ec8c099c1d | 6733 | unchanged blob; 001 review carries over; header returned EN 1-15 / RU 1-15
24. kanji/駄.md | new lesson (whole text reviewed in 001) | b82039a770d1a8986ac5c145bad0b7077d728c9c = b82039a770d1a8986ac5c145bad0b7077d728c9c | 03f5a852ab9e008a341231f380600bb6fc173c926c6e7b463902bc62172ab9dc | 7057 | unchanged blob; 001 review carries over; header returned EN 1-15 (RU whole file returned in 001)
25. words/一瞬.md | wrapper only (contextual edit) | eab60fb6fcb5ec0a277e0a9417d0d41406bf2549 = eab60fb6fcb5ec0a277e0a9417d0d41406bf2549 | 2713d58feb5a727ba074856af9aa5efa8a78f270d22ccafd0977cba5bc43f2aa | 2831 | unchanged blob; 001 review carries over
26. words/下駄.md | wrapper only (contextual edit) | 85899677b36dccb4b9e73869befc729151930dcd = 85899677b36dccb4b9e73869befc729151930dcd | e936d7d5a9ff2b872b596483743a4e95dfb584a6f7ff6731761d4cecfd447826 | 2784 | unchanged blob; 001 review carries over
27. words/事態.md | wrapper only (contextual edit) | a4ea55adbf40640101c40361d8264199c5ad20c5 = a4ea55adbf40640101c40361d8264199c5ad20c5 | b85f57cf452a5b103aff8b24b8a6b9a938146ed09eed040b0588b13ff826e1e4 | 2859 | unchanged blob; 001 review carries over
28. words/井戸.md | wrapper only (contextual edit) | 46f191f32b02b68eb9480d69a4e861eb0eac8c11 = 46f191f32b02b68eb9480d69a4e861eb0eac8c11 | cf86e55b8d40f73d7cdeb6c754906684b8d8193d847b97d101b7ebcef15bc98f | 2335 | unchanged blob; 001 review carries over
29. words/先輩.md | wrapper only (contextual edit) | 6ce718aacc3c151ad9727053a1c79961720b8e45 = 6ce718aacc3c151ad9727053a1c79961720b8e45 | b8c1355253f676120f4af97a79b2a86ccab4022e52b368d32bd3cd239fec632b | 2547 | unchanged blob; 001 review carries over
30. words/匹敵.md | wrapper only (contextual edit) | 8c43e33194741093b1b8b9a085dc4d664f899e90 = 8c43e33194741093b1b8b9a085dc4d664f899e90 | d9b11fb387ca7f11d74d46cf10c36770d7ac77992dde17d40b53c7ba941db902 | 4172 | unchanged blob; 001 review carries over
31. words/妨げる.md | wrapper only (contextual edit) | 3da9bd126ac82a15a26c7d24d8d062e2f183cf3c = 3da9bd126ac82a15a26c7d24d8d062e2f183cf3c | ebb0deeb0e86c670c0e6a685850f6624fc58a711481ea6f87e58b0cb3161566c | 2597 | unchanged blob; 001 review carries over
32. words/嫁.md | wrapper only (contextual edit) | cb3748f9f0611975a7137acd58f46f7e247b4a45 = cb3748f9f0611975a7137acd58f46f7e247b4a45 | 0b3d23415a15512317b364493c2c71bc42bd321a196afe64f8d437586360f413 | 2887 | unchanged blob; 001 review carries over
33. words/嫌.md | wrapper only (contextual edit) | ff0f0d0bd712d20ab47831f5b2d4402e62221284 = ff0f0d0bd712d20ab47831f5b2d4402e62221284 | 6306007b63d5d7a3655d2dec250ac64be058574ff9ba6e92a19a5572c51d6f06 | 2520 | unchanged blob; 001 review carries over
34. words/嫌い.md | wrapper only (contextual edit) | b88abe775d8c6ba569a73d19d53a85872027540b = b88abe775d8c6ba569a73d19d53a85872027540b | 0d3080d562ca33e7090ff4cd8a00c6882f72782e1ede3bafa8425a561b04cff7 | 2413 | unchanged blob; 001 review carries over
35. words/嫌う.md | wrapper only (contextual edit) | 7c4e2344792fd46f1711ce3a05de08a3e8dc3bb7 = 7c4e2344792fd46f1711ce3a05de08a3e8dc3bb7 | bbb9490ac90825db69d4c4a096ea618f92c437d2d99309ebe9a53542eb5cd432 | 2767 | unchanged blob; 001 review carries over
36. words/展覧会.md | wrapper only (contextual edit) | 54acfc8cb779a8d7b5642675b3242ad33683d0f1 = 54acfc8cb779a8d7b5642675b3242ad33683d0f1 | d1b09896e65609d94f9b6a556b1a189dc16d2c64bd273c07bb95b2b7e6ff47a4 | 2296 | unchanged blob; 001 review carries over
37. words/展開.md | wrapper only (contextual edit) | fe84adc3bca86c344995c18d514e0c52513534f5 = fe84adc3bca86c344995c18d514e0c52513534f5 | 1c60ec6be2a8488eac66da2c4c306072705f12b9895fbe12e1c64e553cb2bbc8 | 3823 | unchanged blob; 001 review carries over
38. words/崩す.md | presence edit + wrapper (contextual edit) | 22cbbcddeca0b16f9f893999c567a8da27a133c3 = 22cbbcddeca0b16f9f893999c567a8da27a133c3 | 803830ac4ff1017bf9ae751c454c20e98492b7fb76c1d7d30716cad55357a6e5 | 3642 | unchanged blob; 001 review carries over; section 'kanji combine' returned EN 25-29 / base 28-32 / final 28-32
39. words/崩れる.md | presence edit + wrapper (contextual edit) | d045c3c026729da2fa2bc931a2acac529bc1db49 = d045c3c026729da2fa2bc931a2acac529bc1db49 | ff7a26da144fb85307e36e5d5d7d030de34547ebc7e45359800c471c3aa4be21 | 3580 | unchanged blob; 001 review carries over; section 'kanji combine' returned EN 25-29 / base 27-32 / final 27-32
40. words/後輩.md | wrapper only (contextual edit) | e2f6395b6c1fdd712555ea6dd918664e720b5d92 = e2f6395b6c1fdd712555ea6dd918664e720b5d92 | 7b96691d841252007be81381f89933e43740a6eeaf998dd512331d906d3d0450 | 2931 | unchanged blob; 001 review carries over
41. words/御覧.md | wrapper only (contextual edit) | b9dffe7f0e3cbf6be062c9b88ace36664e20c353 = b9dffe7f0e3cbf6be062c9b88ace36664e20c353 | d4ba0e16f6e58116db44693e54535e8e142957274ab485b2b5736cb1f7b07c5a | 4081 | unchanged blob; 001 review carries over
42. words/怠ける.md | wrapper only (contextual edit) | d1c494c819a71e4966313af8fc5ad55ac0fac3c0 = d1c494c819a71e4966313af8fc5ad55ac0fac3c0 | 756395efce83d9e16ec9f06c1bf50961173b8fecd0c32c0860e97ca962d2cff9 | 3217 | unchanged blob; 001 review carries over
43. words/怠る.md | wrapper only (contextual edit) | 15a827dfcf0e5ada99881339e18053131fe6d4f8 = 15a827dfcf0e5ada99881339e18053131fe6d4f8 | 9dd5a554be96c8e990e2a6a3a8b49e3ceab5f5727d07dd7ac88f36ac347764bd | 3424 | unchanged blob; 001 review carries over
44. words/態度.md | wrapper only (contextual edit) | 7ea6318116f34341340a3c85cedb9465753504ed = 7ea6318116f34341340a3c85cedb9465753504ed | 313a17d7ad8b7bff251b45f716f6d1f66fcea110d6a18398f3c0308f1dd67de5 | 3344 | unchanged blob; 001 review carries over
45. words/戸棚.md | wrapper only (contextual edit) | fdd5b46b6bf88166b8d391fa3bdaaf90a6b98abf = fdd5b46b6bf88166b8d391fa3bdaaf90a6b98abf | a6e4641c92052f75d51740d9f4771eb05af827c4f3cc235505c4c11368d71678 | 2701 | unchanged blob; 001 review carries over
46. words/救う.md | wrapper only (contextual edit) | 93f3cd9225f19db407e3b0e7b80a409f49b9f066 = 93f3cd9225f19db407e3b0e7b80a409f49b9f066 | 41c3e3013ad8cfbabdee311e4fc10c7866a7b064cb0ae64786c3ed9e37d12b69 | 3121 | unchanged blob; 001 review carries over
47. words/救助.md | wrapper only (contextual edit) | 87cd9829e27a8097de627603e5d2711d107397e8 = 87cd9829e27a8097de627603e5d2711d107397e8 | 6c80206f1918f584215912ff871a7a0233d4970449d8d7dedef8075275d36bfa | 2940 | unchanged blob; 001 review carries over
48. words/敵.md | wrapper only (contextual edit) | 2a59aa20074fec12878d214adce748ecdee311f4 = 2a59aa20074fec12878d214adce748ecdee311f4 | 324f85722d06755dfb35d89b24232b8e45ca0043a4f2cfb8fd556f0623d072ba | 2840 | unchanged blob; 001 review carries over
49. words/本棚.md | wrapper only (contextual edit) | 35d39ed20a6916e2dcc513cda48db75db3b32002 = 35d39ed20a6916e2dcc513cda48db75db3b32002 | 214f60a22036a3efb70aa80b785b6b95ed1634a21ec13a580a7bdf0ba6b06fd6 | 2378 | unchanged blob; 001 review carries over
50. words/棚.md | wrapper only (contextual edit) | 25a84d08a0e142a8480813578a0ecf325474aff5 = 25a84d08a0e142a8480813578a0ecf325474aff5 | 262ace7a75c6fce6ed81185b39276896672f14fc9fdcba06c8268fa5941d2697 | 2244 | unchanged blob; 001 review carries over
51. words/機嫌.md | wrapper only (contextual edit) | b400670f4815c8161805f1b6f16f433dc4c60c06 = b400670f4815c8161805f1b6f16f433dc4c60c06 | 6e5a4a9f0e916ea9dbaf97229a4d4371c748abcc0d56607b6e0b2754b7a6d069 | 2917 | unchanged blob; 001 review carries over
52. words/滅多に.md | wrapper only (contextual edit) | 2ea0d80d48b35ec9710415d0f33d8867ec8f941d = 2ea0d80d48b35ec9710415d0f33d8867ec8f941d | be24cecf809139573076c02edcd3bbd5ba47da91957c69128eb07bee61d9678e | 2989 | unchanged blob; 001 review carries over
53. words/火災.md | wrapper only (contextual edit) | 4e122eaf7946315b5070a4cbbce5c553918609e7 = 4e122eaf7946315b5070a4cbbce5c553918609e7 | 18e5830b47e3144ad81ea46ca6055fadbc649e8893af6d9f00cc2110d69d0d59 | 2730 | unchanged blob; 001 review carries over
54. words/災難.md | wrapper only (contextual edit) | f497310db9e8edc0f12ae8d971c03db0e7c36c36 = f497310db9e8edc0f12ae8d971c03db0e7c36c36 | b90775892d16dc60fe8436947c2fcf3325c1f9b8f619e23013490a03a0712c07 | 2685 | unchanged blob; 001 review carries over
55. words/炊く.md | wrapper only (contextual edit) | dbe80af2428a73b5b1a702a847d2aa3a40359b8d = dbe80af2428a73b5b1a702a847d2aa3a40359b8d | bb741790cafa350379c61f3a0ca31739e0664d7c45956dd64acc113c2e37dd78 | 3145 | unchanged blob; 001 review carries over
56. words/炊事.md | wrapper only (contextual edit) | 1d912115f7cc1e471d19f8b85b58c485cf9ea407 = 1d912115f7cc1e471d19f8b85b58c485cf9ea407 | 6d0529c02998bfd6186516261dfb8241f789177884abf28bf9abfbd1cc37ba87 | 2962 | unchanged blob; 001 review carries over
57. words/無駄.md | wrapper only (contextual edit) | dea3fe3c855094cec7a69f260fb04783d2efe3be = dea3fe3c855094cec7a69f260fb04783d2efe3be | b29524b6eff3bd2869af4a4993239348c78e091bb428c34a5c16373433f7d865 | 3082 | unchanged blob; 001 review carries over
58. words/煮える.md | wrapper only (contextual edit) | 703d3e39789e3d9a114f53232cf4c383c5801cbe = 703d3e39789e3d9a114f53232cf4c383c5801cbe | 0813cd6a480b632d4c5c86cd872dbd6804c6e497474b94619bf82e0b4c04283e | 2959 | unchanged blob; 001 review carries over
59. words/煮る.md | wrapper only (contextual edit) | b0541029710fd3e6d907d1981c568c63e339baf2 = b0541029710fd3e6d907d1981c568c63e339baf2 | b02277b60d7ba53169a17424b6663e8766c6c1cf692e1f283ee6eaddb8312342 | 3147 | unchanged blob; 001 review carries over
60. words/状態.md | wrapper only (contextual edit) | 7fd9e8d1ba8b277a6b4b943e0f5d487f730b2988 = 7fd9e8d1ba8b277a6b4b943e0f5d487f730b2988 | 1787c90787e5f9bb876d72fad6629f1d36d00bb1b438e59eb5ff8cac225d69d1 | 2797 | unchanged blob; 001 review carries over
61. words/異なる.md | wrapper only (contextual edit) | 370db96598bb677d0701c2ffcd46153aacc17a86 = 370db96598bb677d0701c2ffcd46153aacc17a86 | e5805497ec8f850453bd8bebd9b8a3e7b09c16ef7f0dba4556792dbe01d80c84 | 2894 | unchanged blob; 001 review carries over
62. words/異常.md | wrapper only (contextual edit) | e836cbf4f1e8c5c55f4ec743d4a06e6c0387bb8f = e836cbf4f1e8c5c55f4ec743d4a06e6c0387bb8f | 31a0efbc111ba59bc53e46c7a623f60b1699023162f8c62c63fe288447bea5b0 | 2986 | unchanged blob; 001 review carries over
63. words/発展.md | wrapper only (contextual edit) | 2bfedbdfcc101b79eac41f75cc667a44819d6119 = 2bfedbdfcc101b79eac41f75cc667a44819d6119 | 3c1e23991004c8f05d2cd3844504d8a53fed4814e17d899abec8498494b58291 | 2841 | unchanged blob; 001 review carries over
64. words/盛り.md | wrapper only (contextual edit) | 29307f59ad182040b67833f325d2c14b93c2e33e = 29307f59ad182040b67833f325d2c14b93c2e33e | 414d6ea410a546733e37c138f957d1cfa500f23f51b12fdc390534586db9e40b | 2546 | unchanged blob; 001 review carries over
65. words/盛る.md | wrapper only (contextual edit) | be50251db301e79365769bfa7ee1ec8eb53fe2dd = be50251db301e79365769bfa7ee1ec8eb53fe2dd | 017c3df955166248facb3051100400a5f7bf872d89ea77ab7ab950cf01e35906 | 4035 | unchanged blob; 001 review carries over
66. words/盛ん.md | wrapper only (contextual edit) | c39aad12526ce03984dec4dd112637cd9bb1538f = c39aad12526ce03984dec4dd112637cd9bb1538f | de795c9219376a64dae4d2b756cc4abedee40491715a36aa1502c59e2c317480 | 2553 | unchanged blob; 001 review carries over
67. words/眺め.md | wrapper only (contextual edit) | f25f311da83bcab3f5211f97ddef69d58ab0fd65 = f25f311da83bcab3f5211f97ddef69d58ab0fd65 | c320a35a125f7393f51d5e89c2da1334633116d81eb055c191af0ee3f87d12d0 | 2599 | unchanged blob; 001 review carries over
68. words/眺める.md | wrapper only (contextual edit) | 17ef047cb3e7a1f2cc9cc425680b800f7f4a1c25 = 17ef047cb3e7a1f2cc9cc425680b800f7f4a1c25 | 96e60c6c0127766b696fe2bd9bb5fdf73243160b2f5b0195812766406573b29e | 2921 | unchanged blob; 001 review carries over
69. words/瞬間.md | wrapper only (contextual edit) | 0c0d912eae58b8f43ec621a6f8b3d225e8d6dfb6 = 0c0d912eae58b8f43ec621a6f8b3d225e8d6dfb6 | d41cf0731d438526966fd779ee8da1003275796146af221008a3d0fafe8ae904 | 2688 | unchanged blob; 001 review carries over
70. words/砕く.md | presence edit + wrapper (contextual edit) | 72a9fce4f1a70ec872f2cc78671810f12d277b37 = 72a9fce4f1a70ec872f2cc78671810f12d277b37 | 529e80aceb666b5036572ff660244b59606e247195559d94344115cf8dfbf8d1 | 3356 | unchanged blob; 001 review carries over; section 'kanji combine' returned EN 25-29 / base 28-33 / final 28-33
71. words/砕ける.md | presence edit + wrapper (contextual edit) | b0e410444c012af98d54478423a4db9b8ae92e54 = b0e410444c012af98d54478423a4db9b8ae92e54 | 6114f3c63c356dd8489d98ed6303ee425e2146615e61f18c29d9887a0e8d9dd9 | 3360 | unchanged blob; 001 review carries over; section 'kanji combine' returned EN 25-29 / base 27-32 / final 27-32
72. words/絶滅.md | wrapper only (contextual edit) | 08c1baec4a60a5eabc73d417ce6a571c2288a7e4 = 08c1baec4a60a5eabc73d417ce6a571c2288a7e4 | 5b9f72fb07e071133ef560996cd57de472635584a03a2bde8f3841272abf140f | 2621 | unchanged blob; 001 review carries over
73. words/花嫁.md | wrapper only (contextual edit) | 0deded080f72dec7d99b2d1ac04cfd658d347180 = 0deded080f72dec7d99b2d1ac04cfd658d347180 | e2b31b82dad0919ef0ba4e14fd6e2febb0d527c9ee77ea2ba750bc2c5a708eca | 2587 | unchanged blob; 001 review carries over
74. words/診る.md | wrapper only (contextual edit) | 0dfac23def6c6ee219b409d7ca6a7961d6f08e15 = 0dfac23def6c6ee219b409d7ca6a7961d6f08e15 | 0b0e6bcb08cb2f2eed74257e535bf3121b1be2de8069e60ab4353f828e8a2894 | 3112 | unchanged blob; 001 review carries over
75. words/診察.md | wrapper only (contextual edit) | 58717210e545d21d9545169f29a33799c1a4c2e6 = 58717210e545d21d9545169f29a33799c1a4c2e6 | 7301201159865f83a70a3ba4903a2d31a191ed1887c28b57a25ebe09986ccedc | 2701 | unchanged blob; 001 review carries over
76. words/診断.md | wrapper only (contextual edit) | 449267621d097bda133333908933456f141d5a9f = 449267621d097bda133333908933456f141d5a9f | 5fc91b6bd8bd723626d2cc5c9c4cf5979f7b9b8d774cc0d13922562e0d7f22f0 | 3032 | unchanged blob; 001 review carries over

## 24 raw stroke assets (mechanical identity only)

Each: same git blob at EN target, 001 and 002; raw sha256 equals the intake target record; no CR; not decoded or normalised.

01. strokes/井.json | 2263da6165dffdc2c75a20891c0e37e1ca13ea71 | ed35ddadbef016b9a38e3a6b8fe2cc401904d708fdf49800933aca86a1f08ae0
02. strokes/妨.json | a2d0d48b705233bb29d6155658bf3e9b9fe8a64f | f6fad285bffb312c46335e7192a76a07b3a1df2ced1e0acf2a77f9531ee229f8
03. strokes/嫁.json | 0b826b08ca9f25612213988e2d2d6bb941dc1d09 | 94dea6598df07ea147e8faecddc4da694a1cf0bd6947bb6138efbb665c612667
04. strokes/嫌.json | 03904ea0b21e6cd8a6336eb3955e6ded691b613c | 20b3e9803e8a52bf4f16771b17696ec88a90be7a902b59289470080ed80ebff9
05. strokes/展.json | caba93ecf1e9e06959f7bef127647e5633efab59 | 2def785f13365f1af9e2b4298a5dfb96d3b417016b57e3a9c0f2410228197e2b
06. strokes/崩.json | f7940f950ff9d96a52ff077f1f2fd67c964aa8a5 | 72d4b72b5910e415c3628d9fd010985dc8a7f8a2fffba173f04d3c91e444d864
07. strokes/怠.json | ca71f85d2b4ad09f1f5bcabe77e64f4261e24610 | 8eff2ad9c6a7eb04f13ecfb08d848b37627dd8dc44f034b0b1c06c65e0ac3075
08. strokes/態.json | 01a9260b887b3263989d23dfa3d8f2601ab0baf6 | 9ad0121f887ac21c9c3d892eb3b335ac504eb68a798e69d5f34323c62da04ae6
09. strokes/救.json | a2fa0b9e89ec9d3de4f2c2dd4c831c2c3b9a652f | 39f4e55f83763fd5558938d2ec1388b6df9659c5503c7c990a09a3631463a50a
10. strokes/敵.json | d586a15053f065e12992799c7bac289a5b28ce88 | c3bdd94a68f5180004566c9d718c5b09c92b9bb82682aae70d046861da3d2ed4
11. strokes/棚.json | 63eb47f53775beccdde5a3810211d88ca94b1288 | d67d8439d5d2c973a08ce77a6b6c932069c6e726608c7e139b3b47ee49be87e9
12. strokes/滅.json | a4e28f31f109de3a85c436c91e79ae0585235ab1 | 341d482607f59967ebeda9d3a76d4a7bcd8ef5928ebe599175aa93c3865f214f
13. strokes/災.json | bb38809af31cd69d867afc75d38fcfde25e351b2 | d140355d64c84a56ad1d606d5f8dd5250ae2f0282d45cf6c7375ca4c4d97aee8
14. strokes/炊.json | 65d09637f4ea41ab2f8c3a04ab0ae1c74cf56d89 | daa36d2c2ee4b47db4bac51af82607e7a97f4e544fc8c216fefe6548b8b6516d
15. strokes/煮.json | 4e599a7a2b198cd90317e638c10c697a77caf48a | 899baa97cc5f90faa82d40b264cbe29e5657d8dba201c67ea216e4c34cfb506e
16. strokes/異.json | 2bd551cd1511bdff4c9a51272e7729daedf4b3b7 | c35c04fa8ef9120fea8e8305e89cbd157623b80920ced1570965418db0bcb3fd
17. strokes/盛.json | 930fcc47e53885747a7098a52257aa1d4124625c | de1f641b48826045ea3df17ab6755e07292198540f657b2439ddfdac876160dd
18. strokes/眺.json | 6f2f6f9ccccdc957252925b2bebfd77354b13b32 | ebabc5a850ca434c2c18046ec1823471addfede8ab13595c6f5b18625a1d83d6
19. strokes/瞬.json | f2cb922702ee82091313606fbcc4b967d10a0bee | 0ea0828743ce67f28716848852f8a7a47a58cdc1b9c4b0a69d17ab2b2257d501
20. strokes/砕.json | bddf22d2cea58cc4a23ab177f27baf90810fe90c | e090a556be6f7e10f9b2a6ba0e005f0ad58a98a55fd2fd8b5e7f38c3f203e44a
21. strokes/覧.json | 085063d822c6a8ddf4b87e27173d1d86dc501fe5 | 731b6ee425f3493a370eadf59f8dca7d53c19c80cade3bec4818518a271d8c94
22. strokes/診.json | 0f456bb4397a7a49493d9e97bbb36bc723d97ecb | cd3af3d1801d2830129f44d234bd6de8d7bbae146928209ce0ac8bcc62e78313
23. strokes/輩.json | 8126d8b5c992c233600c1d6120d99ef72906329a | 508bd0b4207b114f486ac429df69bb358f5f74751f1546fa7cef532bed8cfe56
24. strokes/駄.json | 4f542114566da1f78bc1ab8dcd27a12ea697bdfc | debb4f329ab7964bd24fa193f69a6df2644162f47fc3d50598892048261265eb

## Batch records (blob identical in 001 and 002)

- docs/translation-batches/w40-author-decisions.json | fbab4ba398536a092e0af086e11b9633faf759d9
- docs/translation-batches/w40-intake.json | a3caf7c483bd82e7b247cbe4b1bf1a493d32ddbf
- docs/translation-batches/w40-tooling-contract.md | 51e239f237a18e7903927c31981e4274e989d10c
- docs/translation-batches/w40-reconciliation.md | 75131203ef04595249e4c3f49e530916f9334cf7
- docs/translation-batches/w40-closure-check.py | c62075cbe2661d632d336e47ca6762fc92e14cdc

## Header check result (from the returned lines)

All returned front-matter fields equal the EN target except `title` and `quiz_exclusions`. Every exclusion difference is an order-preserving omission of an absent card: 妨 障; 嫌 怪; 崩 壊; 怠 慢 (field kept as []); 救 丞 援; 敵 抗; 棚 架 卓; 滅 壊; 災 厄 凶; 煮 熟; 異 奇 妙 怪; 盛 充; 眺 看 監; 瞬 瞳; 砕 壊; 覧 視 看 検 仰 監; 輩 僚 属; 駄 劣 (RU 駄 from the 001 return). Total 29 values on 18 cards. 展 嫁 態 炊 診 keep the source list unchanged.
