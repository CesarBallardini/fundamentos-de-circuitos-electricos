function problema_14_47()
  % Problema 14.47 (Alexander y Sadiku, 3.ª ed., sección 14.7): pasabajas RL.
  % H = R/(R + sL); ωc = R/L con R = 10 kΩ y L = 2 mH.
  R = 10e3;
  L = 2e-3;
  printf('H(s) = %s\n', '$\frac{R}{R + sL}$');
  printf('fc = %.6g Hz\n', R / L / (2 * pi));
end
