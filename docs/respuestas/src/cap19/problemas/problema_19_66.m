function problema_19_66()
  % Problema 19.66 (Alexander y Sadiku, 3.ª ed., sección 19.7): conexión en serie de una red y y un resistor común.
  % Figura 19.113.
  za = diag([1/2e-3, 1/10e-3]);   % la red y, con y12 = y21 = 0
  zb = 100 * ones(2);   % el resistor común
  z = za + zb;
  i = (z + diag([60 300])) \ [1; 0];
  z = limpio(z);
  printf('z11 = %.6g Ω\n', real(z(1)));
  printf('z12 = %.6g Ω\n', real(z(2)));
  printf('z21 = %.6g Ω\n', real(z(3)));
  printf('z22 = %.6g Ω\n', real(z(4)));
  printf('Vo/Vs = %.6g\n', real(-300 * i(2)));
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
