function problema_17_82()
  % Problema 17.82 (Alexander y Sadiku, 3.ª ed., problemas de mayor extensión): potencia a partir de los cn.
  % Vrms^2 = c0^2 + 2 sum(|cn|^2); P = Vrms^2/R.
  modulos = [10 8.5 4.2 2.1 0.5 0.2];   % |cn| de n = 0...5 [V]
  printf('P = %s W\n', texto((modulos(1)^2 + 2 * sum(modulos(2:end).^2)) / 4));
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
