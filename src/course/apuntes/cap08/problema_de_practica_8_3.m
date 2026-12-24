function problema_de_practica_8_3()
  % Problema de práctica 8.3 (Alexander y Sadiku, 3.ª ed., sección 8.3, p. 324): raíces de un RLC en serie.
  % Figura 8.8 con R = 10 ohm, L = 5 H y C = 2 mF.
  % Respuesta del libro: 1, 10, -1 ± j9.95, subamortiguada.
  R = 10;  L = 5;  C = 2e-3;
  alfa = R / (2 * L);
  omega0 = 1 / sqrt(L * C);
  if alfa > omega0
    caso = 'sobreamortiguado';
  elseif abs(alfa - omega0) <= 1e-9 * omega0
    caso = 'críticamente amortiguado';
  else
    caso = 'subamortiguado';
  end
  omega_d = sqrt(max(omega0^2 - alfa^2, 0));
  imprimir({'α [Np/s]', alfa; 'ω0 [rad/s]', omega0; 'Re s1,2 [Np/s]', -alfa; 'ωd [rad/s]', omega_d; ...
            'caso', caso});
end

function imprimir(r)
  % Imprime cada magnitud de la lista {clave, valor}: «nombre = valor unidad».
  for k = 1:size(r, 1)
    clave = r{k, 1};
    valor = r{k, 2};
    nombre = clave;
    unidad = '';
    j = strfind(clave, ' [');
    if ~isempty(j) && clave(end) == ']'
      nombre = clave(1:j(1) - 1);
      unidad = clave(j(1) + 2:end - 1);
    end
    if ischar(valor)
      texto = valor;
    else
      texto = strjoin(arrayfun(@(x) sprintf('%.6g', x), valor, 'UniformOutput', false), ', ');
    end
    printf('%s\n', deblank([nombre ' = ' texto ' ' unidad]));
  end
end
