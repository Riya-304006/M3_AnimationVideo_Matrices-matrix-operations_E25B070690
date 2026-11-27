# Voiceover Script (synced to the video)

**Video:** `renders/M3_Matrix_Operations_silent.mp4`, length **6:17.0** (377.03 s).  
**Script:** 55 lines, 711 words, about 113 words per minute (slow and clear). Every line fits inside its time window, and the last line ends 1.5 s before the video ends.

## How to stay in sync

1. **Start each line when the video reaches its start time.** If you finish early, simply wait for the next start time; the gaps are intentional so viewers can look at the calculation.
2. Optional: open the silent video in **VLC** and add `renders/voiceover_cues.srt` as subtitles (Subtitle → Add Subtitle File): the same lines appear as a teleprompter.
3. Record in one take from the very start of the video. If your recording begins before the video, trim it so your first word (“Hi, I'm Riya Singh”) is at 0:00.
4. Combine: `M3_AnimationVideo_Matrices_E25B070690_Code/tools/mix_final.sh narration.wav E25B070690` → `M3_AnimationVideo_Matrices_E25B070690_Video.mp4` (the script stops the output at the exact video length, so the final file is always in sync).


## Scene 1: Hook, the canteen  (0:00.0 – 0:37.3)

| Start | End | Window | On screen | Say |
|---|---|---|---|---|
| **0:00.0** | 0:05.8 | 5.8 s | Title card with your name | Hi, I'm Riya Singh. What does a matrix really represent? Let's find out. |
| **0:05.8** | 0:12.0 | 6.2 s | The canteen appears | Picture our campus canteen. It sells rice, paneer, vegetables, tea and coffee. |
| **0:12.0** | 0:18.1 | 6.1 s | Sticky notes everywhere | The cook must track the cost, calories and protein of everything. What a mess! |
| **0:18.1** | 0:26.0 | 7.9 s | Notes fly into a table | Let's organise it into a table: one column for each ingredient, one row for each property. |
| **0:26.0** | 0:31.1 | 5.1 s | Question caption | But how can we calculate without repeating the same work? |
| **0:31.1** | 0:37.3 | 6.2 s | Lines vanish, brackets appear | Remove the lines, keep the numbers: that's a matrix. But what does it represent? |

## Scene 2: Understanding matrices from zero  (0:37.3 – 1:28.1)

| Start | End | Window | On screen | Say |
|---|---|---|---|---|
| **0:37.3** | 0:42.0 | 4.7 s | Three bowls side by side | Things side by side, left to right, form a row. |
| **0:42.0** | 0:46.7 | 4.7 s | Three cups stacked | Things stacked from top to bottom form a column. |
| **0:46.7** | 0:54.7 | 8.0 s | Rows of the table light up | In our table, row one is cost for every ingredient. Row two is calories, row three is protein. |
| **0:54.7** | 0:59.1 | 4.4 s | Columns light up | Column one is everything about rice. Then paneer, then vegetables. |
| **0:59.1** | 1:02.7 | 3.6 s | 'A =' appears | A matrix: numbers arranged in rows and columns. |
| **1:02.7** | 1:11.0 | 8.3 s | 3 rows × 3 columns | Three rows and three columns, so A is a three-by-three matrix. We always say rows first, then columns. |
| **1:11.0** | 1:19.5 | 8.5 s | a_ij, arrows point to 80 | Every number has an address: a-i-j means row i, column j. So a-two-three is the calories of veg: eighty. |
| **1:19.5** | 1:24.9 | 5.4 s | Arrows point to 60 | And a-one-two is sixty: paneer costs sixty rupees. |
| **1:24.9** | 1:28.1 | 3.2 s | Caption: every number has a job | Every number has a job. |

## Scene 3: Addition and scalar multiplication  (1:28.1 – 2:09.6)

| Start | End | Window | On screen | Say |
|---|---|---|---|---|
| **1:28.1** | 1:33.8 | 5.7 s | Two store-room matrices | Now addition. Two store rooms record their stock in the same layout. |
| **1:33.8** | 1:44.0 | 10.2 s | Matching cells glow one by one | For the total, add numbers in matching positions: one plus five, two plus one, three plus two, four plus three. |
| **1:44.0** | 1:46.0 | 2.0 s | 6, 3, 5, 7 | Six, three, five, seven. |
| **1:46.0** | 1:52.6 | 6.6 s | 2×2 + 2×3: no partner | Both matrices must be the same size, or some numbers have no partner. |
| **1:52.6** | 2:03.8 | 11.2 s | Packs double, ×2 on each entry | Scalar multiplication: tomorrow the canteen wants double. Multiply every entry by two: two, four, six, eight. |
| **2:03.8** | 2:09.6 | 5.8 s | Caption: scalar | The same number multiplies every entry. That number is called a scalar. |

## Scene 4A: Multiplication, the familiar way  (2:09.6 – 2:35.5)

| Start | End | Window | On screen | Say |
|---|---|---|---|---|
| **2:09.6** | 2:20.3 | 10.7 s | Row and column boxes, 1×3 + 2×2 | Now multiplication. In school we take a row of the first, a column of the second: one times three, plus two times two. |
| **2:20.3** | 2:24.1 | 3.8 s | = 3 + 4 = 7 | Three plus four: seven. One entry. |
| **2:24.1** | 2:30.5 | 6.4 s | 16, then 1 and 2 | Row two with column one gives sixteen, and we repeat for every entry. |
| **2:30.5** | 2:35.5 | 5.0 s | Question caption | One entry at a time. What about a whole column? |

## Scene 4B: Column Multiplication  (2:35.5 – 3:15.6)

| Start | End | Window | On screen | Say |
|---|---|---|---|---|
| **2:35.5** | 2:40.4 | 4.9 s | Coloured columns of A | Column multiplication! Each column of A is one ingredient's profile. |
| **2:40.4** | 2:46.7 | 6.3 s | Recipe card becomes v | A recipe: one rice, zero paneer, one veg. Three ingredients, so three entries. |
| **2:46.7** | 2:53.2 | 6.5 s | Rice column copied down | The vector says how much of each complete column to use. Rice: once. |
| **2:53.2** | 2:59.4 | 6.2 s | Paneer column turns to zeros | Paneer: zero times. A column times zero is all zeros, so no paneer. |
| **2:59.4** | 3:08.8 | 9.4 s | Veg column, then row-by-row sums | Veg: once. Now add the complete columns, row by row: fifty, two hundred eighty, seven. |
| **3:08.8** | 3:15.6 | 6.8 s | Cost ₹50 · 280 kcal · 7 g | This bowl costs fifty rupees, with 280 calories and 7 grams of protein. |

## Scene 4C: A matrix on the right is a recipe book  (3:15.6 – 3:57.7)

| Start | End | Window | On screen | Say |
|---|---|---|---|---|
| **3:15.6** | 3:25.2 | 9.6 s | Recipe cards become vectors | But the canteen has a whole menu. Three recipes become three column vectors, placed side by side. |
| **3:25.2** | 3:32.4 | 7.2 s | B formed, rows boxed | A matrix on the right is a recipe book! Its rows match A's columns. |
| **3:32.4** | 3:38.3 | 5.9 s | AB = [A×Recipe 1 | …] | Each column of AB is A times one recipe. Dish one we already know. |
| **3:38.3** | 3:49.5 | 11.2 s | Dish 2 and Dish 3 equations | Dish two, one of everything: one-ten, five-thirty, twenty-five. Dish three: one-fifty, five-eighty, thirty-nine. |
| **3:49.5** | 3:57.7 | 8.2 s | Column 2 highlighted | So one column of AB is one complete dish. A recipe book makes the whole menu. |

## Scene 4D: Row Multiplication  (3:57.7 – 4:43.2)

| Start | End | Window | On screen | Say |
|---|---|---|---|---|
| **3:57.7** | 4:03.7 | 6.0 s | Rows of A coloured | Now row multiplication. The rows of A are cost, calories and protein. |
| **4:03.7** | 4:11.6 | 7.9 s | Cost row placed left of B | Put the cost row on the left of B. It says how much of each row to use. |
| **4:11.6** | 4:18.7 | 7.1 s | Scaled rows of B | Twenty times the rice row, plus sixty times paneer, plus thirty times veg. |
| **4:18.7** | 4:21.5 | 2.8 s | [50 110 150] | The cost of every dish! |
| **4:21.5** | 4:32.0 | 10.5 s | Calories and protein rows | Same for the calories row and the protein row. Row by row, we get exactly the same AB. |
| **4:32.0** | 4:43.2 | 11.2 s | Column box and row box on AB | Each column of AB is one dish. Each row is one property across every dish. Same product, two ways. |

## Scene 4E: Why three viewpoints?  (4:43.2 – 5:02.7)

| Start | End | Window | On screen | Say |
|---|---|---|---|---|
| **4:43.2** | 4:55.5 | 12.3 s | Three cards appear | Why three viewpoints? One number? Row times column. One whole dish? The column way. One property for every dish? The row way. |
| **4:55.5** | 5:02.7 | 7.2 s | Final gold line | None is always faster. Same multiplication, different viewpoints, better understanding. |

## Scene 5: Dimensions and meaning  (5:02.7 – 5:41.6)

| Start | End | Window | On screen | Say |
|---|---|---|---|---|
| **5:02.7** | 5:06.2 | 3.5 s | A B = AB, all 3×3 | Three-by-three times three-by-three gives three-by-three. |
| **5:06.2** | 5:13.3 | 7.1 s | (m×n)(n×p) = (m×p) | In general, the inside numbers must match; the outside numbers give the answer's size. |
| **5:13.3** | 5:21.5 | 8.2 s | properties × ingredients … | Every recipe needs an amount for every ingredient. The answer: properties for each dish. |
| **5:21.5** | 5:26.6 | 5.1 s | 3 ≠ 2, cannot multiply | No veg row? Then no answer. The sizes don't match. |
| **5:26.6** | 5:32.8 | 6.2 s | AB ≠ BA | And order matters: BA is not equal to AB. |
| **5:32.8** | 5:41.6 | 8.8 s | Pixel grid moves up | A black-and-white picture is a matrix of zeros and ones. Multiplying by U moves its rows up. |

## Scene 6: Summary & Credits  (5:41.6 – 6:15.5)

| Start | End | Window | On screen | Say |
|---|---|---|---|---|
| **5:41.6** | 5:48.0 | 6.4 s | Takeaway 1 | To sum up: a matrix organises information, and every position has meaning. |
| **5:48.0** | 5:53.0 | 5.0 s | Takeaway 2 | Addition matches entries; a scalar scales every entry. |
| **5:53.0** | 5:57.9 | 4.9 s | Takeaway 3 | Multiply by entries, columns, or rows: pick your question. |
| **5:57.9** | 6:06.5 | 8.6 s | Table → matrix → finished menu | From a messy canteen, to a table, to a matrix, to a complete menu. |
| **6:06.5** | 6:15.5 | 9.0 s | Summary & Credits frame | My references, music credit and AI disclosure are on screen. I recorded this narration myself. Thanks for watching! |

---

## Plain read-along version

`0:00.0`  Hi, I'm Riya Singh. What does a matrix really represent? Let's find out.  
`0:05.8`  Picture our campus canteen. It sells rice, paneer, vegetables, tea and coffee.  
`0:12.0`  The cook must track the cost, calories and protein of everything. What a mess!  
`0:18.1`  Let's organise it into a table: one column for each ingredient, one row for each property.  
`0:26.0`  But how can we calculate without repeating the same work?  
`0:31.1`  Remove the lines, keep the numbers: that's a matrix. But what does it represent?  
`0:37.3`  Things side by side, left to right, form a row.  
`0:42.0`  Things stacked from top to bottom form a column.  
`0:46.7`  In our table, row one is cost for every ingredient. Row two is calories, row three is protein.  
`0:54.7`  Column one is everything about rice. Then paneer, then vegetables.  
`0:59.1`  A matrix: numbers arranged in rows and columns.  
`1:02.7`  Three rows and three columns, so A is a three-by-three matrix. We always say rows first, then columns.  
`1:11.0`  Every number has an address: a-i-j means row i, column j. So a-two-three is the calories of veg: eighty.  
`1:19.5`  And a-one-two is sixty: paneer costs sixty rupees.  
`1:24.9`  Every number has a job.  
`1:28.1`  Now addition. Two store rooms record their stock in the same layout.  
`1:33.8`  For the total, add numbers in matching positions: one plus five, two plus one, three plus two, four plus three.  
`1:44.0`  Six, three, five, seven.  
`1:46.0`  Both matrices must be the same size, or some numbers have no partner.  
`1:52.6`  Scalar multiplication: tomorrow the canteen wants double. Multiply every entry by two: two, four, six, eight.  
`2:03.8`  The same number multiplies every entry. That number is called a scalar.  
`2:09.6`  Now multiplication. In school we take a row of the first, a column of the second: one times three, plus two times two.  
`2:20.3`  Three plus four: seven. One entry.  
`2:24.1`  Row two with column one gives sixteen, and we repeat for every entry.  
`2:30.5`  One entry at a time. What about a whole column?  
`2:35.5`  Column multiplication! Each column of A is one ingredient's profile.  
`2:40.4`  A recipe: one rice, zero paneer, one veg. Three ingredients, so three entries.  
`2:46.7`  The vector says how much of each complete column to use. Rice: once.  
`2:53.2`  Paneer: zero times. A column times zero is all zeros, so no paneer.  
`2:59.4`  Veg: once. Now add the complete columns, row by row: fifty, two hundred eighty, seven.  
`3:08.8`  This bowl costs fifty rupees, with 280 calories and 7 grams of protein.  
`3:15.6`  But the canteen has a whole menu. Three recipes become three column vectors, placed side by side.  
`3:25.2`  A matrix on the right is a recipe book! Its rows match A's columns.  
`3:32.4`  Each column of AB is A times one recipe. Dish one we already know.  
`3:38.3`  Dish two, one of everything: one-ten, five-thirty, twenty-five. Dish three: one-fifty, five-eighty, thirty-nine.  
`3:49.5`  So one column of AB is one complete dish. A recipe book makes the whole menu.  
`3:57.7`  Now row multiplication. The rows of A are cost, calories and protein.  
`4:03.7`  Put the cost row on the left of B. It says how much of each row to use.  
`4:11.6`  Twenty times the rice row, plus sixty times paneer, plus thirty times veg.  
`4:18.7`  The cost of every dish!  
`4:21.5`  Same for the calories row and the protein row. Row by row, we get exactly the same AB.  
`4:32.0`  Each column of AB is one dish. Each row is one property across every dish. Same product, two ways.  
`4:43.2`  Why three viewpoints? One number? Row times column. One whole dish? The column way. One property for every dish? The row way.  
`4:55.5`  None is always faster. Same multiplication, different viewpoints, better understanding.  
`5:02.7`  Three-by-three times three-by-three gives three-by-three.  
`5:06.2`  In general, the inside numbers must match; the outside numbers give the answer's size.  
`5:13.3`  Every recipe needs an amount for every ingredient. The answer: properties for each dish.  
`5:21.5`  No veg row? Then no answer. The sizes don't match.  
`5:26.6`  And order matters: BA is not equal to AB.  
`5:32.8`  A black-and-white picture is a matrix of zeros and ones. Multiplying by U moves its rows up.  
`5:41.6`  To sum up: a matrix organises information, and every position has meaning.  
`5:48.0`  Addition matches entries; a scalar scales every entry.  
`5:53.0`  Multiply by entries, columns, or rows: pick your question.  
`5:57.9`  From a messy canteen, to a table, to a matrix, to a complete menu.  
`6:06.5`  My references, music credit and AI disclosure are on screen. I recorded this narration myself. Thanks for watching!  
