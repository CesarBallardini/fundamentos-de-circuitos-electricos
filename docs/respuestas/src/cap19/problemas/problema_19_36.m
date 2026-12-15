function problema_19_36()
  % Problema 19.36 (Alexander y Sadiku, 3.ª ed., sección 19.4): ganancias de una red h con fuente y carga.
  % Figura 19.94.
  h11 = 16; h12 = 3; h21 = -2; h22 = 0.01;
  A = [1 -h11 -h12 0;   % V1 = h11 I1 + h12 V2   (incógnitas V1, I1, V2, I2)
       0 -h21 -h22 1;   % I2 = h21 I1 + h22 V2
       1 4 0 0;         % V1 + 4 I1 = 10
       0 0 1 25];       % V2 + 25 I2 = 0
  x = A \ [0; 0; 10; 0];
  printf('a) V2/V1 = %.6g\n', real(x(3) / x(1)));
  printf('b) I2/I1 = %.6g\n', real(x(4) / x(2)));
  printf('c) I1/V1 = %.6g S\n', real(x(2) / x(1)));
  printf('d) V2/I1 = %.6g Ω\n', real(x(3) / x(2)));
end
