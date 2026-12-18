function problema_7_57()
  % Problema 7.57 (Alexander y Sadiku, 3.ª ed., sección 7.6): dos ramas RL que se descargan por separado.
  v0 = 5 / (1 / 6 + 1 / 5 + 1 / 20);
  i1 = v0 / 5; tau1 = 2.5 / 5;
  i2 = v0 / 20; tau2 = 4 / 20;
  printf('i1(t) = %s A\n', sprintf('$%.4ge^{-%.4gt}$', i1, 1 / tau1));
  printf('i2(t) = %s A\n', sprintf('$%.4ge^{-%.4gt}$', i2, 1 / tau2));
  printf('τ1 = %.6g s\n', tau1);
  printf('τ2 = %.6g s\n', tau2);
end
