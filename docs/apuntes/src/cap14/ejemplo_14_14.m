function ejemplo_14_14()
  % Ejemplo 14.14 (Alexander y Sadiku, 3.ª ed., sección 14.9, p. 651): escalamiento de un Butterworth de cuarto orden.
  % Kf = 2π·50 kHz, Km = 10⁴; L' = (Km/Kf)L y C' = C/(KmKf) (figura 14.48).
  % Respuesta del libro: L1' = 58.82 mH, L2' = 24.35 mH, C1' = 588.2 pF, C2' = 243.5 pF.
  Kf = 2 * pi * 50e3;
  Km = 10e3 / 1;
  printf('Km = %.6g\n', Km);
  printf('Kf = %.6g\n', Kf);
  printf('L1'' = %.6g mH\n', Km / Kf * 1.848 * 1e3);
  printf('L2'' = %.6g mH\n', Km / Kf * 0.765 * 1e3);
  printf('C1'' = %.6g pF\n', 1.848 / (Km * Kf) * 1e12);
  printf('C2'' = %.6g pF\n', 0.765 / (Km * Kf) * 1e12);
end
