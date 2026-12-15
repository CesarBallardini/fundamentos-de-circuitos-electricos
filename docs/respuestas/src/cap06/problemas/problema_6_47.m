function problema_6_47()
  % Problema 6.47 (Alexander y Sadiku, 3.ª ed., sección 6.4): el resistor que iguala las energías en cd.
  % Figura 6.70 en cd: vC = R iL; C (R iL)^2 = L iL^2 da R = sqrt(L/C).
  R = sqrt(4e-3 / 160e-6);   % Ohm
  printf('R = %.6g Ω\n', R);
end
