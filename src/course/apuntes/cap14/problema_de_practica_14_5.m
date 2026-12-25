function problema_de_practica_14_5()
  % Problema de práctica 14.5 (Alexander y Sadiku, 3.ª ed., sección 14.4, p. 628): un polo en cero y uno cuadrático.
  % s² + 80s + 400: ωn = 20 rad/s, ζ = 2; K = 10/400.
  % Respuesta del libro: los diagramas de la figura 14.18.
  b = 80; c = 400;
  omega_n = sqrt(c);
  K = 10 / c;
  raiz = sqrt(b^2 - 4 * c);
  h1 = 10 / (1j * ((1j)^2 + b * 1j + c));
  printf('K = %.6g\n', K);
  printf('ωn = %.6g rad/s\n', omega_n);
  printf('ζ = %.6g\n', b / (2 * omega_n));
  printf('polos del factor cuadrático = %s\n', lista([(-b + raiz) / 2, (-b - raiz) / 2]));
  printf('pendientes de la asíntota = %s dB/década\n', lista([-20 -60]));
  printf('fase en ω → 0 y en ω → ∞ = %s °\n', lista([-90 -270]));
  printf('HdB de la asíntota en ω = 1 = %.6g dB\n', 20 * log10(K));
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
