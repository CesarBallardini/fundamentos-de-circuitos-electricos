function problema_2_67()
  % Problema 2.67 (Alexander y Sadiku, 3.ª ed., sección 2.8): el error de carga de un voltímetro.
  % Divisor de corriente; el voltímetro queda en paralelo con 4 kΩ (figura 2.127).
  vo = @(r4) 2e-3 * 5e3 / (5e3 + 1e3 + r4) * r4;   % divisor de corriente, con r4 la rama de 4 kΩ
  v0 = vo(4e3);
  v6 = vo(1 / (1/4e3 + 1/6e3));
  v36 = vo(1 / (1/4e3 + 1/36e3));
  printf('a) Vo = %.6g V\n', v0);
  printf('b) Vo'' = %.6g V\n', v6);
  printf('c) error 6 kΩ = %.6g %%\n', abs(v0 - v6) / v0 * 100);
  printf('d) error 36 kΩ = %.6g %%\n', abs(v0 - v36) / v0 * 100);
end
