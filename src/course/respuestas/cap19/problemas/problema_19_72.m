function problema_19_72()
  % Problema 19.72 (Alexander y Sadiku, 3.ª ed., sección 19.7): conexión serie-paralelo de dos redes h.
  % Figura 19.119.
  h = [25 4; -4 1] + [16 1; -1 0.5];
  z = [det(h) h(1, 2); -h(2, 1) 1] / h(2, 2);
  z = limpio(z);
  printf('z11 = %.6g Ω\n', real(z(1)));
  printf('z12 = %.6g Ω\n', real(z(2)));
  printf('z21 = %.6g Ω\n', real(z(3)));
  printf('z22 = %.6g Ω\n', real(z(4)));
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
