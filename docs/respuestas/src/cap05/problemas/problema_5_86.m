function problema_5_86()
  % Problema 5.86 (Alexander y Sadiku, 3.ª ed., sección 5.10): amplificador de instrumentación de ganancia 200.
  % vo = 200 (v2 - v1).
  A = 200;
  printf('a) vo = %.6g V\n', A * (0.386 - 0.402));
  printf('b) vo = %.6g V\n', A * (1.011 - 1.002));
end
