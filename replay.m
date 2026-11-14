% Regenerate the feature values of Table 8 (panel a) in PMC5866873 (J Healthc Eng 2018, 4581272).
% Runs in MATLAB and in GNU Octave.
%
% MATLAB's default generator (a fresh session, or rng('default')) is the Mersenne Twister seeded
% with 5489. Octave has no rng('default'), so the same Mersenne Twister state is loaded from
% mt19937_seed5489_state.txt (624 state words plus the position word, as Octave expects); the first
% two draws are then 0.8147 and 0.9058, MATLAB's well-known first values.

if exist('OCTAVE_VERSION', 'builtin')
  rand('state', load('mt19937_seed5489_state.txt'));
else
  rng('default');
end
first = rand(1, 2);                 % check: 0.8147 0.9058 (counted among the 3,880 earlier draws)
rand(3878, 1);                      % the rest of the 3,880 earlier draws, discarded
rt1    = 10*rand(10, 1);            % "rt1"
delta1 = 20*rand(10, 1);            % "delta1"
rt2    = 10*rand(10, 1);            % "rt2"
delta2 = 20*rand(10, 1);            % "delta2"

% published values (table8.csv columns: attempt, Mode, rt1, delta1, ANN prediction 1, rt2, delta2, ANN prediction 2)
fid = fopen('table8.csv'); fgetl(fid);
P = zeros(10, 4);
for i = 1:10
  parts = strsplit(fgetl(fid), ',');
  P(i, :) = str2double(parts([3 4 6 7]));
end
fclose(fid);
G = [rt1 delta1 rt2 delta2];

% cells not claimed: rt2 attempts 6-10 (printed values equal rt1), delta2 attempts 5 and 7
claimed = true(10, 4);
claimed(6:10, 3) = false;
claimed(5, 4) = false;
claimed(7, 4) = false;

printf('first draws: %.4f %.4f\n\n', first);
printf('%2s | %12s | %14s | %12s | %14s   (published / generated, floor to 2 dp)\n', '#', 'rt1', 'delta1', 'rt2', 'delta2');
for i = 1:10
  printf('%2d | %5.2f %6.2f | %6.2f %6.2f | %5.2f %6.2f | %6.2f %6.2f\n', i, P(i,1), floor(100*G(i,1) + 1e-9)/100, ...
         P(i,2), floor(100*G(i,2) + 1e-9)/100, P(i,3), floor(100*G(i,3) + 1e-9)/100, P(i,4), floor(100*G(i,4) + 1e-9)/100);
end
ok = floor(100*G + 1e-9) == round(100*P);
printf('\n%d of %d claimed cells reproduced exactly at 2 decimals in MATLAB/Octave.\n', nnz(ok & claimed), nnz(claimed));
