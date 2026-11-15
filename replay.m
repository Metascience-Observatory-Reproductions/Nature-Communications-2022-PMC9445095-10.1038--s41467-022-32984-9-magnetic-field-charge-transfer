% Regenerate the replicate values of the Source Data workbook (Supplementary Data 1) of Lin, Zhu,
% Tang & Wang, "Spin-selected electron transfer in liquid-solid contact electrification",
% Nature Communications 13, 5230 (2022), https://doi.org/10.1038/s41467-022-32984-9, from MATLAB's
% default random stream.  Runs in MATLAB and in GNU Octave.
%
% z = randn(2850, 1) after rng('default') is read at the listed positions; each replicate cell is
% round(a + b*z(position), 2), printed to 2 decimals.  The positions are the same as in replay.py
% (0-based there, 1-based here: position p of replay.py is z(p + 1)).
%
% MATLAB: rng('default'); randn is MATLAB's own.  Octave's randn is a different algorithm, so there
% the same Mersenne Twister state (mt19937_seed5489_state.txt: 624 words, then a position line) is
% loaded into zig_randn_from_state.m, which rebuilds MATLAB's ziggurat transform.

nz = 2850;
if exist('OCTAVE_VERSION', 'builtin')
  z = zig_randn_from_state(nz, 'mt19937_seed5489_state.txt');
else
  rng('default');
  z = randn(nz, 1);
end
printf('first draws: %.4f %.4f %.4f %.4f  (MATLAB: 0.5377 1.8339 -2.2588 0.8622)\n', z(1:4));

% sheet, Excel row, a, b, stream positions (0-based) of cells B, C, D, ...
B = {
  'Figure 1c', 5, 9.0, 2.04, '61-65,67-74,78-79';
  'Figure 1c', 7, 44.03, 2.04, '26-38';
  'Figure 1c', 12, 5.2, 0.64, '100,102,104,106-107,109-112,114-119';
  'Figure 1c', 13, 6.0, 0.74, '121-123,125-133,135,137-138';
  'Figure 1c', 14, 10.0, 0.84, '140,142-144,146,148-155,157-158';
  'Figure 1c', 15, 30.0, 2.02, '160-168,173-178';
  'Figure 1c', 16, 56.5, 3.24, '180,182-188,190-192,195-196,198-199';
  'Figure 1c', 20, 3.9, 0.64, '200-207,210-215,218';
  'Figure 1c', 21, 4.0, 1.04, '221-223,225-230,234-239';
  'Figure 1c', 23, 5.8, 1.24, '260,262,264-266,269-277,279';
  'Figure 1d', 4, -1.06, 0.5, '301-305,308-317';
  'Figure 1d', 5, 8.0, 1.24, '320,322-326,329-334,336-337,339';
  'Figure 1d', 6, 18.7, 1.68, '340-341,343-348,351-355,357,359';
  'Figure 1d', 8, 71.8, 2.64, '385-399';
  'Figure 1d', 12, 4.086, 0.86, '420-434';
  'Figure 1d', 13, 6.0, 1.04, '435-449';
  'Figure 1d', 14, 10.19, 1.36, '450-464';
  'Figure 1d', 15, 21.58, 2.04, '495-509';
  'Figure 1d', 16, 44.63, 3.24, '510-524';
  'Figure 1d', 20, 2.87, 1.24, '525-539';
  'Figure 1d', 21, 3.0, 0.64, '540-554';
  'Figure 1d', 22, 5.08, 1.08, '555-569';
  'Figure 1d', 23, 4.35, 1.24, '570-584';
  'Figure 1d', 24, 4.63, 0.98, '585-599';
  'Figure 1e', 4, 3.78, 0.64, '600-614';
  'Figure 1e', 5, 9.0, 1.72, '615-629';
  'Figure 1e', 6, 21.244, 2.44, '690-704';
  'Figure 1e', 7, 45.603, 2.62, '720-734';
  'Figure 1e', 8, 64.72, 2.5, '735-749';
  'Figure 1e', 12, 5.32, 0.7, '750-764';
  'Figure 1e', 13, 6.0, 0.42, '765-779';
  'Figure 1e', 14, 17.19, 1.68, '795-809';
  'Figure 1e', 15, 34.45, 2.1, '825-839';
  'Figure 1e', 16, 53.56, 3.12, '840-854';
  'Figure 1e', 20, 4.04, 1.04, '885-899';
  'Figure 1e', 21, 5.0, 0.92, '915-929';
  'Figure 1e', 22, 7.67, 1.04, '930-944';
  'Figure 1e', 23, 3.19, 0.64, '945-959';
  'Figure 1e', 24, 2.03, 0.96, '990-1004';
  'Figure 1f', 4, -0.21, 0.64, '1005-1019';
  'Figure 1f', 5, 6.0, 1.24, '1065-1079';
  'Figure 1f', 6, 22.5, 2.5, '1110-1124';
  'Figure 1f', 7, 46.6, 6.4, '1140-1154';
  'Figure 1f', 8, 65.8, 5.04, '1155-1169';
  'Figure 1f', 13, 9.0, 0.68, '1185-1199';
  'Figure 1f', 14, 12.2, 0.64, '1200-1214';
  'Figure 1f', 15, 19.6, 1.66, '1215-1229';
  'Figure 1f', 16, 43.8, 4.12, '1275-1289';
  'Figure 1f', 20, 3.89, 0.7, '1290-1304';
  'Figure 1f', 21, 7.0, 0.92, '1335-1349';
  'Figure 1f', 22, 9.01, 1.04, '1350-1364';
  'Figure 1f', 23, 6.4, 1.56, '1395-1409';
  'Figure 1f', 24, 9.4, 1.12, '1410-1424';
  'Figure 2a', 14, 184.8, 10.0, '1425-1439';
  'Figure 2a', 15, 194.0, 9.6, '1560-1574';
  'Figure 2a', 16, 206.0, 10.8, '1575-1589';
  'Figure 2a', 18, 226.8, 10.8, '1665-1679';
  'Figure 2a', 19, 241.6, 11.6, '1680-1694';
  'Figure 2a', 24, 189.2, 9.2, '1695-1709';
  'Figure 2a', 25, 211.6, 10.0, '1710-1724';
  'Figure 2a', 26, 237.2, 11.2, '1725-1739';
  'Figure 2a', 27, 256.8, 13.2, '1770-1784';
  'Figure 2a', 28, 282.4, 12.0, '1800-1814';
  'Figure 2a', 29, 306.0, 14.4, '1845-1859';
  'Figure 2b', 4, 254.4, 12.0, '1890-1904';
  'Figure 2b', 5, 272.8, 12.8, '1905-1919';
  'Figure 2b', 6, 286.4, 15.2, '1920-1934';
  'Figure 2b', 7, 304.0, 15.6, '1935-1949';
  'Figure 2b', 8, 320.0, 17.2, '1965-1979';
  'Figure 2b', 9, 340.0, 16.4, '2025-2039';
  'Figure 2b', 14, 256.4, 12.4, '2055-2069';
  'Figure 2b', 15, 282.4, 14.0, '2085-2099';
  'Figure 2b', 16, 309.2, 13.2, '2115-2129';
  'Figure 2b', 17, 336.0, 15.6, '2130-2144';
  'Figure 2b', 18, 368.0, 17.2, '2145-2159';
  'Figure 2b', 19, 394.8, 16.4, '2160-2174';
  'Figure 2c', 5, 0.5, 0.25, '2175-2189';
  'Figure 2c', 6, 3.0, 0.35, '2190-2204';
  'Figure 2c', 7, 4.5, 0.55, '2205-2219';
  'Figure 2c', 9, 30.5, 2.65, '2250-2264';
  'Figure 2c', 13, 1.5, 0.1, '2265-2279';
  'Figure 2c', 14, 3.0, 0.4, '2280-2294';
  'Figure 2c', 15, 5.5, 0.6, '2310-2324';
  'Figure 2c', 16, 12.5, 1.1, '2340-2354';
  'Figure 2c', 17, 24.5, 2.5, '2355-2369';
  'Figure 2c', 21, 1.0, 0.3, '2370-2384';
  'Figure 2c', 22, 2.0, 0.3, '2385-2399';
  'Figure 2c', 23, 4.0, 0.45, '2400-2414';
  'Figure 2c', 24, 7.5, 0.65, '2415-2429';
  'Figure 2c', 25, 8.0, 0.6, '2445-2459';
  'Figure 2c', 29, 1.5, 0.3, '2475-2489';
  'Figure 2c', 30, 2.0, 0.25, '2490-2504';
  'Figure 2c', 31, 3.0, 0.55, '2505-2519';
  'Figure 2c', 32, 4.0, 0.8, '2520-2534';
  'Figure 2c', 33, 6.0, 1.2, '2535-2549';
  'Figure 2d', 11, 24.5, 2.5, '2355-2369';
  'Figure 2d', 12, 8.0, 0.6, '2445-2459';
  'Figure 2e', 3, 68.4, 5.84, '2550-2564';
  'Figure 2e', 5, 41.2, 3.92, '2610-2624';
  'Figure 2e', 6, 29.2, 2.48, '2640-2654';
  'Figure 2e', 7, 20.8, 1.36, '2670-2684';
  'Figure 2e', 8, 8.4, 0.92, '2685-2699';
  'Figure 2e', 13, 57.204, 4.08, '2730-2744';
  'Figure 2e', 14, 44.964, 5.4, '2760-2774';
  'Figure 2e', 15, 25.55, 4.08, '2775-2789';
  'Figure 2e', 16, 21.1, 3.44, '2790-2804';
  'Figure 2e', 17, 12.94, 1.4, '2820-2834';
  'Figure 2e', 18, 4.5, 0.6, '2835-2849';
  'Figure 3a', 4, 240.8, 11.2, '15-29';
  'Figure 3a', 7, 300.0, 16.8, '120-134';
  'Figure 3a', 8, 276.0, 12.8, '135-149';
  'Figure 3a', 9, 304.8, 12.8, '165-179';
  'Figure 3b', 4, 337.2, 15.6, '210-224';
  'Figure 3b', 5, 398.8, 17.2, '375-389';
  'Figure 3b', 6, 377.2, 16.4, '405-419';
  'Figure 3b', 7, 396.0, 16.0, '420-434';
  'Figure 3b', 8, 380.8, 15.6, '435-449';
};

% published values: key 'sheet|row' -> 15 replicate cells B..P
fid = fopen('PMC9445095-magnetic-field-charge-transfer.csv'); fgetl(fid);
pub = containers.Map();
while true
  ln = fgetl(fid);
  if ~ischar(ln), break; end
  p = strsplit(ln, ',', 'CollapseDelimiters', false);
  vals = zeros(1, 15);
  for i = 1:15
    if isempty(p{6 + i}), vals(i) = NaN; else vals(i) = str2double(p{6 + i}); end
  end
  pub([p{1} '|' p{2}]) = vals;
end
fclose(fid);

ngood = 0; nbad = 0;
for r = 1:size(B, 1)
  sheet = B{r, 1}; xr = B{r, 2}; a = B{r, 3}; b = B{r, 4};
  pos = [];
  parts = strsplit(B{r, 5}, ',');
  for k = 1:numel(parts)
    lh = strsplit(parts{k}, '-');
    lo = str2double(lh{1}); hi = str2double(lh{end});
    pos = [pos, lo:hi];
  end
  v = pub([sheet '|' num2str(xr)]);
  for i = 1:numel(pos)
    g = a + b * z(pos(i) + 1);
    if abs(floor(g * 100 + 0.5) / 100 - v(i)) < 1e-6
      ngood = ngood + 1;
    else
      nbad = nbad + 1;
      printf('mismatch: %s row %d cell %d: published %.2f, generated %.6f\n', sheet, xr, i, v(i), g);
    end
  end
end
printf('%d of %d claimed cells reproduced exactly at the printed 2 decimals\n', ngood, ngood + nbad);
if nbad > 0, exit(1); end
