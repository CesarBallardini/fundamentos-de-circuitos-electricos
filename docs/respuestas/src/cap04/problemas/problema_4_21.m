function problema_4_21()
  % Problema 4.21 (Alexander y Sadiku, 3.ª ed., sección 4.4): una transformación y un divisor.
  % 12 V con 6 ohm pasa a 2 A con 6 ohm; 4 A sobre 6 || 3 ohm dan vo; io = (12 - vo)/6.
  i_total = 12 / 6 + 2;              % 12 V con 6 ohm -> 2 A, más la fuente de 2 A
  vo = i_total * 6 * 3 / (6 + 3);
  printf('vo = %.6g V\n', vo);
  printf('io = %.6g A\n', (12 - vo) / 6);
end
