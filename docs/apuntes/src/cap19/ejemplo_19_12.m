function ejemplo_19_12()
  % Ejemplo 19.12 (Alexander y Sadiku, 3.ª ed., sección 19.7, p. 874): una red z en serie con un resistor común.
  z = [12 8; 8 20] + 10 * ones(2);   % en serie se suman los z
  I = (z + diag([5 20])) \ [1; 0];   % Vs = 1 V
  z = limpio(z);
  printf('z11 = %.6g Ω\n', real(z(1)));
  printf('z12 = %.6g Ω\n', real(z(2)));
  printf('z21 = %.6g Ω\n', real(z(3)));
  printf('z22 = %.6g Ω\n', real(z(4)));
  printf('V2/Vs = %.6g\n', real(-20 * I(2)));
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
