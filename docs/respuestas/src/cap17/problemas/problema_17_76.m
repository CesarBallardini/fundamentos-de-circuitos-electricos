function problema_17_76()
  % Problema 17.76 (Alexander y Sadiku, 3.ª ed., sección 17.8): R para que la salida lleve el 70 % de la potencia.
  % Potencia de vo: 50 - 50 tanh(Rp/2)/Rp = 35; R = 10 Rp/(10 - Rp).
  potencia = @(rp) 50 - 50 * tanh(rp / 2) ./ rp;   % valor medio de vo^2
  rp = fzero(@(x) potencia(x) - 0.7 * 50, [0.1 9.99]);
  printf('Rp = 10∥R = %s Ω\n', texto(rp));
  printf('R mínima = %s Ω\n', texto(10 * rp / (10 - rp)));
end

function x = limpio(x)
  % Pone en cero los restos de redondeo (menos de 1e-12 de la escala) y quita el signo de los ceros.
  escala = max([1, abs(x(:)).']);
  re = real(x);
  im = imag(x);
  re(abs(re) < 1e-12 * escala) = 0;
  im(abs(im) < 1e-12 * escala) = 0;
  if all(im == 0)
    x = re + 0;
  else
    x = complex(re + 0, im + 0);
  end
end

function s = texto(x)
  % Números con 6 cifras separados por comas; un complejo se escribe a+bj.
  partes = cell(1, numel(x));
  for k = 1:numel(x)
    if imag(x(k)) == 0
      partes{k} = sprintf('%.6g', real(x(k)));
    else
      partes{k} = sprintf('%.6g%+.6gj', real(x(k)), imag(x(k)));
    end
  end
  s = strjoin(partes, ', ');
end
