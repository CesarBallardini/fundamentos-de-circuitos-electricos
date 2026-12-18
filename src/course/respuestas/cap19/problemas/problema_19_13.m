function problema_19_13()
  % Problema 19.13 (Alexander y Sadiku, 3.ª ed., sección 19.2): potencia en la carga de una red z.
  % Figura 19.74.
  z = [40 60; 80 100];
  ZL = 5 + 4j;
  i = (z + diag([10 ZL])) \ [50; 0];
  I2 = limpio(i(2));
  printf('I2 = %.6g%+.6gj A\n', real(I2), imag(I2));
  printf('P = %.6g W\n', real(abs(I2)^2 * real(ZL)));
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
