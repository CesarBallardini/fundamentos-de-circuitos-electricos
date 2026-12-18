function ejemplo_14_3()
  % Ejemplo 14.3 (Alexander y Sadiku, 3.ª ed., sección 14.4, pp. 624–625): diagrama de Bode con dos esquinas.
  % Forma estándar H = 10jω/((1 + jω/2)(1 + jω/10)): K = 200/(2·10).
  % Respuesta del libro: esquinas en 2 y 10 rad/s; pendientes +20, 0 y −20 dB/década; fase de 90° a −90°.
  polos = [2 10];
  K = 200 / prod(polos);
  pendientes = 20 - 20 * (0:numel(polos));   % el cero en el origen, y −20 por cada polo
  printf('K = %.6g\n', K);
  printf('esquinas = %s rad/s\n', lista(sort(polos)));
  printf('pendientes de la asíntota = %s dB/década\n', lista(pendientes));
  printf('fase en ω → 0 y en ω → ∞ = %s °\n', lista([90, 90 - 90 * numel(polos)]));
end

function texto = lista(x)
  % Los valores separados por comas, con 6 cifras.
  texto = strjoin(arrayfun(@(v) sprintf('%.6g', v), x, 'UniformOutput', false), ', ');
end
