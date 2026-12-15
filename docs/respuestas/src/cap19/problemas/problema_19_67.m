function problema_19_67()
  % Problema 19.67 (Alexander y Sadiku, 3.ª ed., sección 19.7): tres T iguales en paralelo.
  % Figura 19.114.
  z = [30+10, 10; 10, 40+10];   % una T: [Z1 + Z3, Z3; Z3, Z2 + Z3]
  y = 3 * inv(z);   % las tres en paralelo
  dy = det(y);
  T = [-y(2, 2) -1; -dy -y(1, 1)] / y(2, 1);
  T = limpio(T);
  printf('A = %.6g\n', real(T(1)));
  printf('B = %.6g Ω\n', real(T(2)));
  printf('C = %.6g S\n', real(T(3)));
  printf('D = %.6g\n', real(T(4)));
end

function v = limpio(m)
  % Los valores de m por filas, sin el redondeo: un valor menor que 1e-10 veces el mayor es 0, y una parte real
  % o imaginaria menor que 1e-11 veces su valor también (y + 0 quita el signo de -0).
  v = reshape(m.', 1, []);
  v(abs(v) <= 1e-10 * max(abs(v))) = 0;
  re = real(v);
  im = imag(v);
  re(abs(re) <= 1e-11 * abs(v)) = 0;
  im(abs(im) <= 1e-11 * abs(v)) = 0;
  v = complex(re + 0, im + 0);
end
