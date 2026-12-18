function problema_6_77()
  % Problema 6.77 (Alexander y Sadiku, 3.ª ed., sección 6.6): la entrada de un integrador con pérdidas.
  % Figura 6.92: vi = -(Ri/Rf) vo - Ri C dvo/dt = -vo - dvo/dt por tramos.
  % vi = -vo - dvo/dt con vo = 4t, 8 - 4t y 4t - 16 V en cada tramo.
  printf('vi(t) = %s V\n', '$-4-4t$ en 0 < t < 1 s; $4t-4$ en 1 < t < 3 s; $12-4t$ en 3 < t < 4 s');
end
