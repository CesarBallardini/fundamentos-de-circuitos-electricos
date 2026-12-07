function varargout = ejemplo_2_6()
  % Ejemplo 2.6 (Alexander y Sadiku, 3.a ed., seccion 2.4): LTK con una fuente dependiente (figura 2.23).
  % Planteo por lazos: incognitas [i; vo], con la variable de control vo como incognita mas.
  % Respuesta del libro: i = -8 A, vo = 48 V.
  A = [4 + 6, 2;    % lazo: -12 + 4 i + 2 vo - 4 + 6 i = 0
       6,     1];   % control: vo = -6 i
  b = [12 + 4; 0];
  x = A \ b;
  i = x(1); vo = x(2);
  P = [4*i^2, 6*i^2, 12*(-i), 2*vo*i, 4*(-i)];
  r = struct('A', A, 'b', b, 'i', i, 'vo', vo, 'P', P, 'sumaP', sum(P));
  if nargout > 0
    varargout{1} = r;
  else
    printf('i = %.4f A\nvo = %.4f V\n', i, vo);
    printf('Suma de potencias absorbidas: %.2e W\n', r.sumaP);
  end
end

%!test
%! r = ejemplo_2_6();
%! assert(r.i, -8, 1e-12);
%! assert(r.vo, 48, 1e-12);
%! assert(r.sumaP, 0, 1e-9);
