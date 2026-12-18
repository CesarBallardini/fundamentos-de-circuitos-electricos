function problema_19_11()
  % Problema 19.11 (Alexander y Sadiku, 3.ª ed., sección 19.2): equivalente en T de una red recíproca.
  z = [6+3j, 5-2j; 5-2j, 8-1j];
  printf('Z1 (serie, entrada) = %.6g%+.6gj Ω\n', real(limpio(z(1, 1) - z(1, 2))), imag(limpio(z(1, 1) - z(1, 2))));
  printf('Z3 (rama común) = %.6g%+.6gj Ω\n', real(limpio(z(1, 2))), imag(limpio(z(1, 2))));
  printf('Z2 (serie, salida) = %.6g%+.6gj Ω\n', real(limpio(z(2, 2) - z(1, 2))), imag(limpio(z(2, 2) - z(1, 2))));
  printf('a ω = 1 rad/s = %s\n', '1 Ω + 5 H; 5 Ω + 0.5 F; 3 Ω + 1 H');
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
