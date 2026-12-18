function problema_4_94()
  % Problema 4.94 (Alexander y Sadiku, 3.ª ed., problemas de mayor extensión): atenuador en L.
  % Divisor de tensión y resistencia de salida; en b), Thevenin de 1.5 V y 100 ohm con la carga.
  rp = 100 * 8 / 7;     % 7Rp/8 = 100 ohm
  rs = 7 * rp - 100;    % Rg + Rs = 7Rp
  vth = 0.125 * 12;     % tensión de salida sin carga
  printf('a) Rs = %.6g Ω\n', rs);
  printf('a) Rp = %.6g Ω\n', rp);
  printf('b) i con 50 Ω = %.6g mA\n', vth / (100 + 50) * 1e3);
end
