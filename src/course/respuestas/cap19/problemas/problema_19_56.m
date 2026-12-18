function problema_19_56()
  % Problema 19.56 (Alexander y Sadiku, 3.ª ed., sección 19.6): ganancia de tensión de una red h con fuente y carga.
  % Figura 19.107.
  h11 = 500; h12 = 1e-4; h21 = 100; h22 = 2e-6;
  A = [1 -h11 -h12 0;   % V1 = h11 I1 + h12 V2   (incógnitas V1, I1, V2, I2)
       0 -h21 -h22 1;   % I2 = h21 I1 + h22 V2
       1 1000 0 0;      % V1 + 1000 I1 = Vs = 1
       0 0 1 2000];     % V2 + 2000 I2 = 0
  x = A \ [0; 0; 1; 0];
  printf('Vo/Vs = %.6g\n', real(x(3)));
end
