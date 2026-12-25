function problema_de_practica_14_4()
  % Problema de práctica 14.4 (Alexander y Sadiku, 3.ª ed., sección 14.4, p. 626): un cero en el origen y un polo doble.
  % Forma estándar H = 0.125jω/((1 + jω/4)(1 + jω/10)²).
  % Respuesta del libro: los diagramas de la figura 14.16.
  K = 50 / (4 * 10^2);
  h4 = 50j * 4 / ((4j + 4) * (4j + 10)^2);
  printf('K = %.6g\n', K);
  printf('esquinas = %s rad/s\n', lista([4 10]));
  printf('pendientes de la asíntota = %s dB/década\n', lista([20 0 -40]));
  printf('fase en ω → 0 y en ω → ∞ = %s °\n', lista([90 -180]));
  printf('HdB de la asíntota en ω = 4 = %.6g dB\n', 20 * log10(4 * K));
  printf('HdB exacta en ω = 4 = %.6g dB\n', 20 * log10(abs(h4)));
end

function texto = lista(x)
  % Los valores separados por comas, con 6 cifras; un complejo como a+bj.
  partes = cell(1, numel(x));
  for k = 1:numel(x)
    if abs(imag(x(k))) > 1e-9 * abs(x(k))
      partes{k} = sprintf('%.6g%+.6gj', real(x(k)), imag(x(k)));
    else
      partes{k} = sprintf('%.6g', real(x(k)));
    end
  end
  texto = strjoin(partes, ', ');
end
