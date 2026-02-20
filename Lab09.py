/* --- PROLOG CODE --- */
/* Base Case: Moving 1 disk is direct */
move(1, Source, Dest, _) :-
 write('Move disk from '), write(Source), 
 write(' to '), write(Dest), nl.
/* Recursive Case: Moving N disks */
move(N, Source, Dest, Aux) :-
 N > 1,
 M is N - 1,
 move(M, Source, Aux, Dest), /* Step 1: N-1 from Src to Aux */
 move(1, Source, Dest, Aux), /* Step 2: Move Largest to Dest */
 move(M, Aux, Dest, Source). /* Step 3: N-1 from Aux to Dest */
/* --- QUERY ---
?- move(3, left, right, middle).
*/

