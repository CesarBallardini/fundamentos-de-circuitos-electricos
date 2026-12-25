function problema_de_practica_14_2()
  % Problema de práctica 14.2 (Alexander y Sadiku, 3.ª ed., sección 14.2, p. 617): una impedancia, ceros y polos.
  % Vo/Ii = (5 + 10/s) || (3 + 2s) = 5(s + 2)(s + 1.5)/(s² + 4s + 5) (figura 14.7).
  % Respuesta del libro: ceros en −2 y −1.5; polos en −2 ± j.
  num = 5 * conv([1 2], [1 1.5]);
  den = [1 4 5];
  raices = @(p) (-p(2) + [1 -1] * sqrt(p(2)^2 - 4 * p(1) * p(3))) / (2 * p(1));   % +√ primero
  z1 = 5 + 1 / (0.1j);   % en s = j, es decir ω = 1 rad/s
  z2 = 3 + 2j;
  z = z1 * z2 / (z1 + z2);
  printf('numerador = %s\n', lista(num));
  printf('denominador = %s\n', lista(den));
  printf('ceros = %s\n', lista(raices(num)));
  printf('polos = %s\n', lista(raices(den)));
  printf('Vo/Ii en 1 rad/s, módulo = %.6g Ω\n', abs(z));
  printf('Vo/Ii en 1 rad/s, fase = %.6g °\n', angle(z) * 180 / pi);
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
