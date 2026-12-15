function problema_10_94()
  % Problema 10.94 (Alexander y Sadiku, 3.ª ed., sección 10.9): diseño de un oscilador de Colpitts de 50 kHz.
  % Un diseño posible: C1 = C2 = 20 nF, L para 50 kHz, Rf/Ri = 1.2.
  C1 = 20e-9; C2 = 20e-9;
  CT = C1*C2 / (C1 + C2);
  L = 1 / ((2*pi*50e3)^2 * CT);
  Ri = 100; Rf = 120;                         % kΩ
  f0_kHz = 1 / (2*pi*sqrt(L*CT)) / 1e3;
  printf('C1 = %.6g nF\n', C1*1e9);
  printf('C2 = %.6g nF\n', C2*1e9);
  printf('L = %.6g mH\n', L*1e3);
  printf('Ri = %.6g kΩ\n', Ri);
  printf('Rf = %.6g kΩ\n', Rf);
  printf('f0 = %.6g kHz\n', f0_kHz);
end
