function ejemplo_14_2()
  % Ejemplo 14.2 (Alexander y Sadiku, 3.ª ed., sección 14.2, p. 617): ganancia de corriente, ceros y polos.
  % Io/Ii = (4 + 2s)/(4 + 2s + 1/(0.5s)) = s(s + 2)/(s² + 2s + 1) (figura 14.6).
  % Respuesta del libro: ceros en 0 y −2; polo doble en −1.
  num = conv([2 4], [0.5 0]);   % (4 + 2s)·0.5s
  den = num + [0 0 1];
  raices = @(p) (-p(2) + [1 -1] * sqrt(p(2)^2 - 4 * p(1) * p(3))) / (2 * p(1));   % +√ primero
  printf('numerador = %s\n', lista(num));
  printf('denominador = %s\n', lista(den));
  printf('ceros = %s\n', lista(raices(num)));
  printf('polos = %s\n', lista(raices(den)));
  ganancia = polyval(num, 1j) / polyval(den, 1j);   % en s = jω con ω = 1 rad/s
  printf('|Io/Ii| en 1 rad/s = %.6g\n', abs(ganancia));
  printf('fase de Io/Ii en 1 rad/s = %.6g °\n', angle(ganancia) * 180 / pi);
end

function texto = lista(x)
  % Los valores separados por comas, con 6 cifras.
  texto = strjoin(arrayfun(@(v) sprintf('%.6g', v), x, 'UniformOutput', false), ', ');
end
