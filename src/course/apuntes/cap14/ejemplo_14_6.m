function ejemplo_14_6()
  % Ejemplo 14.6 (Alexander y Sadiku, 3.ª ed., sección 14.4, p. 628): H(s) leída de un diagrama de Bode.
  % Cero en el origen, K = 10^(40/20) y polos en 1, 5 y 20 rad/s (figura 14.19).
  % Respuesta del libro: H(s) = 10⁴s/((s + 1)(s + 5)(s + 20)).
  K = 10^(40 / 20);   % la recta de +20 dB/década pasa por 40 dB en ω = 1
  polos = [1 5 20];
  printf('K = %.6g\n', K);
  printf('esquinas = %s rad/s\n', lista(polos));
  printf('coeficiente del numerador = %.6g\n', K * prod(polos));
end

function texto = lista(x)
  % Los valores separados por comas, con 6 cifras.
  texto = strjoin(arrayfun(@(v) sprintf('%.6g', v), x, 'UniformOutput', false), ', ');
end
