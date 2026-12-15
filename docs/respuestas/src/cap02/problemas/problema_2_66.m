function problema_2_66()
  % Problema 2.66 (Alexander y Sadiku, 3.ª ed., sección 2.8): un voltímetro de 20 kΩ/V llevado a 50 V.
  % Ife = 1/(20 kΩ/V) = 50 µA; Rn = 50/Ife - Rm; p = Ife^2 Rn.
  i_fe = 1 / 20e3;                 % A
  Rn = 50 / i_fe - 10 / i_fe;      % Ω
  printf('a) Rn = %.6g kΩ\n', Rn / 1e3);
  printf('b) p = %.6g mW\n', i_fe^2 * Rn * 1e3);
end
