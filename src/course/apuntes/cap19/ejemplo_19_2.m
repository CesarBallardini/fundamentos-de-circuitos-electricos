function ejemplo_19_2()
  % Ejemplo 19.2 (Alexander y Sadiku, 3.ª ed., sección 19.2, p. 854): corrientes de una red z con fuente y carga.
  z = [40, 20j; 30j, 50];
  I = (z + diag([0 10])) \ [100; 0];   % V2 = -10 I2
  printf('I1 = %.6g A\n', real(I(1)));
  printf('I2 = %.6g%+.6gj A\n', real(I(2)), imag(I(2)));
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
