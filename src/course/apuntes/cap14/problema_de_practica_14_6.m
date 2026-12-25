function problema_de_practica_14_6()
  % Problema de práctica 14.6 (Alexander y Sadiku, 3.ª ed., sección 14.4, p. 629): H(s) leída de un diagrama de Bode.
  % H = (1 + s/0.5)/((1 + s)(1 + s/10)²) = 200(s + 0.5)/((s + 1)(s + 10)²) (figura 14.20).
  % Respuesta del libro: H(s) = 200(s + 0.5)/((s + 1)(s + 10)²).
  K = 10^(0 / 20);
  cero = 0.5;
  polos = [1 10 10];
  h = 200 * (3j + 0.5) / ((3j + 1) * (3j + 10)^2);
  printf('K = %.6g\n', K);
  printf('cero = %.6g rad/s\n', cero);
  printf('polos = %s rad/s\n', lista(polos));
  printf('coeficiente del numerador = %.6g\n', K * prod(polos) / cero);
  printf('nivel de la meseta = %.6g dB\n', 20 * log10(1 / cero));
  printf('HdB exacta en ω = 3 = %.6g dB\n', 20 * log10(abs(h)));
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
