function problema_de_practica_14_3()
  % Problema de práctica 14.3 (Alexander y Sadiku, 3.ª ed., sección 14.4, p. 625): Bode de un cero y dos polos.
  % Forma estándar H = (1 + jω/2)/(jω(1 + jω/10)): K = 5·2/10 = 1.
  % Respuesta del libro: los diagramas de la figura 14.14.
  h1 = 5 * (1j + 2) / (1j * (1j + 10));
  printf('K = %.6g\n', 5 * 2 / 10);
  printf('esquinas = %s rad/s\n', lista([2 10]));
  printf('pendientes de la asíntota = %s dB/década\n', lista([-20 0 -20]));
  printf('fase en ω → 0 y en ω → ∞ = %s °\n', lista([-90 -90]));
  printf('HdB exacta en ω = 1 = %.6g dB\n', 20 * log10(abs(h1)));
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
