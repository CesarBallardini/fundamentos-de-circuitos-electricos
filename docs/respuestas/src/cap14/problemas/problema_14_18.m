function problema_14_18()
  % Problema 14.18 (Alexander y Sadiku, 3.ª ed., sección 14.4): magnitud y fase de una H de tercer orden.
  % H = (7s² + s + 4)/(s³ + 8s² + 14s + 5); el mínimo de |H|, en una grilla de 90 001 puntos entre 0.3 y 1.2.
  num = [7 1 4];
  den = [1 8 14 5];
  omegas = [0.5, 0.75, 1.0, 2.0, 5.0, 10.0];
  h = @(w) polyval(num, 1i * w) ./ polyval(den, 1i * w);
  grilla = linspace(0.3, 1.2, 90001);
  [~, k] = min(abs(h(grilla)));
  minimo = grilla(k);
  printf('H(0) = %.6g\n', num(end) / den(end));
  printf('ω = %s rad/s\n', lista(omegas));
  printf('|H| = %s dB\n', lista(20 * log10(abs(h(omegas)))));
  printf('fase = %s °\n', lista(angle(h(omegas)) * 180 / pi));
  printf('ω del mínimo de |H| = %.6g rad/s\n', minimo);
  printf('|H| mínimo = %.6g dB\n', 20 * log10(abs(h(minimo))));
end

function texto = lista(x)
  % Los valores separados por comas, con 6 cifras.
  texto = strjoin(arrayfun(@(v) sprintf('%.6g', v), x, 'UniformOutput', false), ', ');
end
