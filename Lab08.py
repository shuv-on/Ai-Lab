/* --- PROLOG CODE --- */
/* 1. Sum of two numbers */
calc_sum(A, B, Result) :-
 Result is A + B.
/* 2. Product of two numbers */
calc_mul(A, B, Result) :-
 Result is A * B.
/* 3. Find Maximum of two numbers */
find_max(X, Y, Max) :-
 X >= Y,
 Max is X.
find_max(X, Y, Max) :-
 X < Y,
 Max is Y.
/* 4. Calculate Average */
avg(X, Y, Ans) :-
 Ans is (X + Y) / 2.
/* --- QUERIES ---
?- calc_sum(5, 10, S).
 Output: S = 15.
?- find_max(100, 20, M).
 Output: M = 100.
*/
