function problema_10_92()
  % Problema 10.92 (Alexander y Sadiku, 3.ª ed., sección 10.9): oscilador con un tanque LC.
  % Ro para ganancia de lazo 1; f0 = 1/(2 pi sqrt(LC)).
  L = 10e-6; C = 2e-9;
  ganancia = 1 + 1e6/100e3;
  Ro_k = 10 * (ganancia - 1);                 % 11 10/(10 + Ro) = 1
  f0_MHz = 1 / (2*pi*sqrt(L*C)) / 1e6;
  printf('a) Ro = %.6g kΩ\n', Ro_k);
  printf('b) f0 = %.6g MHz\n', f0_MHz);
end
