function problema_4_87()
  % Problema 4.87 (Alexander y Sadiku, 3.ª ed., sección 4.10): transductor medido con un amperímetro.
  % Divisor de corriente Is Rs/(Rs + Rm) con Rm = 20 ohm y 2020 ohm; luego Rm = 4020 ohm.
  i1 = 9.975e-3; i2 = 9.876e-3;                   % lecturas con Rm = 20 ohm y 2020 ohm
  rs = (i2 * 2020 - i1 * 20) / (i1 - i2);         % i1 (Rs + 20) = i2 (Rs + 2020)
  i_s = i1 * (rs + 20) / rs;
  printf('a) Is = %.6g mA\n', i_s * 1e3);
  printf('a) Rs = %.6g kΩ\n', rs / 1e3);
  printf('b) lectura con 4 kΩ = %.6g mA\n', i_s * rs / (rs + 4020) * 1e3);
end
